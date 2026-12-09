import json
import sqlite3

import fitz
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker

from app.api.v1 import reports as reports_api
from app.api.v1.router import router
from app.database.base import Base
from app.database.migrations import (
    migrate_report_patient_screening_columns,
    migrate_report_test_normalized_columns,
)
from app.database.session import engine as live_engine
from app.database.session import get_db
from app.models import MedicalTest
from app.prolog_integration import fact_syncer
from app.services import report_service


@pytest.fixture
def catalog_api(monkeypatch, tmp_path):
    database_path = tmp_path / "medexpert_multi_disease.db"
    source = live_engine.raw_connection()
    try:
        with sqlite3.connect(database_path) as destination:
            source.driver_connection.backup(destination)
    finally:
        source.close()

    audit_engine = create_engine(
        f"sqlite:///{database_path}",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=audit_engine)
    migrate_report_test_normalized_columns(audit_engine)
    migrate_report_patient_screening_columns(audit_engine)
    test_session = sessionmaker(bind=audit_engine, autoflush=False, autocommit=False)

    def override_db():
        db = test_session()
        try:
            yield db
        finally:
            db.close()

    app = FastAPI()
    app.include_router(router, prefix="/api/v1")
    app.dependency_overrides[get_db] = override_db
    upload_dir = tmp_path / "uploads"
    monkeypatch.setattr(reports_api, "UPLOAD_DIR", upload_dir)
    monkeypatch.setattr(report_service, "UPLOAD_DIR", upload_dir)
    monkeypatch.setattr(fact_syncer, "FACTS_PATH", tmp_path / "db_synced_facts.pl")
    monkeypatch.delenv("USE_MOCK_PROLOG", raising=False)

    with TestClient(app) as client:
        yield client, test_session

    app.dependency_overrides.clear()
    audit_engine.dispose()


def _pdf(lines: list[str]) -> bytes:
    document = fitz.open()
    page = document.new_page(width=612, height=792)
    page.insert_text((48, 48), "SYNTHETIC LABORATORY REPORT", fontsize=16)
    for index, line in enumerate(lines):
        page.insert_text((48, 90 + index * 24), line, fontsize=11)
    data = document.tobytes()
    document.close()
    return data


def _upload_and_verify(client: TestClient, data: bytes, form_data: dict) -> tuple[int, dict]:
    uploaded = client.post(
        "/api/v1/reports",
        data=form_data,
        files={"file": ("multi-panel.pdf", data, "application/pdf")},
    )
    assert uploaded.status_code == 201, uploaded.text
    report_id = uploaded.json()["id"]
    extracted = client.post(f"/api/v1/reports/{report_id}/ocr")
    assert extracted.status_code == 200, extracted.text
    assert extracted.json()["tests"]
    for row in extracted.json()["tests"]:
        response = client.patch(
            f"/api/v1/reports/{report_id}/tests/{row['id']}",
            json={"verified": True},
        )
        assert response.status_code == 200, response.text
    return report_id, extracted.json()


def _catalog_lines(test_session, values: dict[str, float]) -> list[str]:
    with test_session() as db:
        tests = {
            row.code: row
            for row in db.query(MedicalTest).filter(MedicalTest.code.in_(values)).all()
        }
    assert set(values) <= set(tests)
    return [
        f"{tests[code].name} {value:g} {tests[code].canonical_unit}"
        for code, value in values.items()
    ]


def test_multi_disease_upload_verification_analysis_and_persistence(catalog_api):
    client, test_session = catalog_api
    disease_codes = [
        "anemia_indicator",
        "elevated_fasting_glucose",
        "high_creatinine_indicator",
    ]
    invalid_sex = client.post(
        "/api/v1/reports",
        data={"disease_codes": json.dumps(disease_codes), "patient_sex": "unspecified"},
        files={"file": ("invalid-sex.pdf", _pdf(["Hemoglobin 12.5 g/dL"]), "application/pdf")},
    )
    assert invalid_sex.status_code == 422

    with test_session() as db:
        report_tests = {
            row.code: row
            for row in db.query(MedicalTest)
            .filter(MedicalTest.code.in_(["hemoglobin", "fasting_glucose", "creatinine"]))
            .all()
        }
    lines = [
        f"{report_tests['hemoglobin'].name} 12.5 {report_tests['hemoglobin'].canonical_unit}",
        f"{report_tests['fasting_glucose'].name} 152 {report_tests['fasting_glucose'].canonical_unit}",
        f"{report_tests['creatinine'].name} 2.2 {report_tests['creatinine'].canonical_unit}",
    ]
    report_id, extracted = _upload_and_verify(
        client,
        _pdf(lines),
        {
            "disease_codes": json.dumps(disease_codes),
            "patient_sex": "female",
        },
    )
    uploaded = client.get(f"/api/v1/reports/{report_id}")
    assert uploaded.status_code == 200
    assert uploaded.json()["disease_code"] == disease_codes[0]
    assert uploaded.json()["disease_codes"] == disease_codes
    assert uploaded.json()["patient_sex"] == "female"
    verified_rows = uploaded.json()["tests"]
    assert len(verified_rows) == len(extracted["tests"])
    assert all(row["verified"] for row in verified_rows)
    assert len({row["test_code"] for row in verified_rows}) == len(verified_rows)
    assert {
        row["test_code"] for row in verified_rows
    } == {"hemoglobin", "fasting_glucose", "creatinine"}

    response = client.post(
        f"/api/v1/reports/{report_id}/analyze",
        json={"patient_sex": "female"},
    )
    assert response.status_code == 200, response.text
    analysis = response.json()
    assert analysis["result"]["engine_mode"] == "swi-prolog"
    results = analysis["result"]["disease_results"]
    assert {item["disease_code"] for item in results} == set(disease_codes)
    assert all(item["engine_mode"] == "swi-prolog" for item in results)
    assert analysis["result"]["screened_count"] == 3
    assert analysis["result"]["patient_sex"] == "female"

    saved = client.get(f"/api/v1/reports/{report_id}/analysis")
    assert saved.status_code == 200
    assert saved.json()["result"]["disease_results"] == results


def test_hemoglobin_uses_sex_specific_reference_ranges(catalog_api):
    client, test_session = catalog_api
    values = {"hemoglobin": 12.5}
    lines = _catalog_lines(test_session, values)
    results = {}

    for sex in ("male", "female"):
        report_id, _ = _upload_and_verify(
            client,
            _pdf(lines),
            {"disease_code": "anemia_indicator", "patient_sex": sex},
        )
        response = client.post(
            f"/api/v1/reports/{report_id}/analyze",
            json={},
        )
        assert response.status_code == 200, response.text
        results[sex] = response.json()["result"]

    male = results["male"]
    female = results["female"]
    assert male["engine_mode"] == female["engine_mode"] == "swi-prolog"
    assert male["risk_level"] == "elevated"
    assert female["risk_level"] == "normal"
    male_hemoglobin = next(
        marker for marker in male["abnormal_markers"]
        if marker["test_code"] == "hemoglobin"
    )
    assert "13.2" in male_hemoglobin["reference_range"]
    male_evidence = " ".join(
        evidence
        for rule in male["triggered_rules"]
        for evidence in rule["evidence"]
    )
    assert "13.2" in male_evidence
    assert "male" in male_evidence
    assert female["abnormal_markers"] == []


def test_report_screening_migration_adds_columns_without_losing_rows():
    engine = create_engine("sqlite://")
    try:
        with engine.begin() as connection:
            connection.execute(
                text("CREATE TABLE reports (id INTEGER PRIMARY KEY, disease_code VARCHAR(80))")
            )
            connection.execute(
                text("INSERT INTO reports (id, disease_code) VALUES (7, 'legacy_condition')")
            )

        migrate_report_patient_screening_columns(engine)
        migrate_report_patient_screening_columns(engine)

        columns = {column["name"] for column in inspect(engine).get_columns("reports")}
        assert {"patient_sex", "disease_codes"} <= columns
        with engine.connect() as connection:
            row = connection.execute(
                text("SELECT id, disease_code FROM reports WHERE id = 7")
            ).one()
        assert tuple(row) == (7, "legacy_condition")
    finally:
        engine.dispose()
