import sqlite3
from io import BytesIO

import fitz
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker

from app.api.v1 import reports as reports_api
from app.api.v1.router import router
from app.database.base import Base
from app.database.session import engine as live_engine
from app.database.session import get_db
from app.models import Disease, DiseaseTest, MedicalTest, SeedFinding, TestAlias, UnitConversion
from app.prolog_integration import fact_syncer
from app.prolog_integration.prolog_runner import _resolve_swipl
from app.services import report_service


@pytest.fixture
def live_catalog_api(monkeypatch, tmp_path):
    database_path = tmp_path / "medexpert_predeploy.db"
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


def _upload_and_extract(client: TestClient, data: bytes, filename: str = "audit.pdf"):
    uploaded = client.post(
        "/api/v1/reports",
        files={"file": (filename, data, "application/pdf")},
    )
    assert uploaded.status_code == 201, uploaded.text
    report_id = uploaded.json()["id"]
    extracted = client.post(f"/api/v1/reports/{report_id}/ocr")
    assert extracted.status_code == 200, extracted.text
    return report_id, extracted.json()


def _verify_rows(client: TestClient, report_id: int, report: dict) -> dict[str, dict]:
    verified = {}
    for row in report["tests"]:
        response = client.patch(
            f"/api/v1/reports/{report_id}/tests/{row['id']}",
            json={"verified": True},
        )
        assert response.status_code == 200, response.text
        verified[row["test_code"]] = response.json()
    return verified


def _analyze(client: TestClient, report_id: int, disease_code: str) -> dict:
    response = client.post(
        f"/api/v1/reports/{report_id}/analyze",
        json={"disease_code": disease_code},
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["engine_label"] == "SWI-Prolog Expert Screening"
    assert body["result"]["engine_mode"] == "swi-prolog"
    return body


def test_real_catalog_directional_multispecialty_conversion_and_history(live_catalog_api):
    client, test_session = live_catalog_api
    target_diseases = {
        "hypoglycemia_alert",
        "elevated_fasting_glucose",
        "high_hba1c",
        "high_alt_indicator",
        "high_creatinine_indicator",
        "high_tsh_pattern",
        "thrombocytopenia",
    }

    with test_session() as db:
        assert {
            "diseases",
            "medical_tests",
            "disease_tests",
            "test_aliases",
            "unit_conversions",
        } <= set(inspect(db.get_bind()).get_table_names())
        diseases = {row.code for row in db.query(Disease).all()}
        assert target_diseases <= diseases
        assert db.query(DiseaseTest).count() > 0

        conversion = (
            db.query(UnitConversion)
            .filter(UnitConversion.test_code == "fasting_glucose")
            .one()
        )
        assert (conversion.from_unit, conversion.to_unit) == ("mmol/L", "mg/dL")
        glucose_alias = (
            db.query(TestAlias)
            .filter(
                TestAlias.test_code == "fasting_glucose",
                TestAlias.alias == "fasting glucose",
            )
            .one()
        )
        assert glucose_alias.alias

        tests = {row.code: row for row in db.query(MedicalTest).all()}
        values = {
            "fasting_glucose": 152,
            "hba1c": 7.6,
            "alt": 98,
            "creatinine": 2.2,
            "tsh": 8.9,
            "hemoglobin": 9.4,
            "platelets": 90000,
        }
        panel_lines = [
            f"{tests[code].name} {value:g} {tests[code].canonical_unit}"
            for code, value in values.items()
        ]
        disease_tests = {
            row.disease_code: row.test_code
            for row in db.query(DiseaseTest)
            .filter(DiseaseTest.disease_code.in_(target_diseases))
            .all()
        }
        finding_directions = {
            row.code: row.direction
            for row in db.query(SeedFinding)
            .filter(SeedFinding.code.in_(target_diseases))
            .all()
        }
        assert set(disease_tests) == target_diseases
        assert set(finding_directions) == target_diseases

    panel_id, extracted = _upload_and_extract(client, _pdf(panel_lines))
    assert extracted["status"] == "needs_review"
    panel_rows = _verify_rows(client, panel_id, extracted)
    assert set(panel_rows) == set(values)
    assert panel_rows["hemoglobin"]["value"] == pytest.approx(9.4)

    for disease_code in (
        "elevated_fasting_glucose",
        "high_hba1c",
        "high_alt_indicator",
        "high_creatinine_indicator",
        "high_tsh_pattern",
        "thrombocytopenia",
    ):
        analyzed = _analyze(client, panel_id, disease_code)
        result = analyzed["result"]
        assert result["risk_level"] == "elevated"
        marker = next(
            row
            for row in result["abnormal_markers"]
            if row["test_code"] == disease_tests[disease_code]
        )
        assert marker["flag"] == finding_directions[disease_code]

    # A catalog alias and non-canonical unit must be resolved before Prolog evaluates it.
    conversion_id, conversion_report = _upload_and_extract(
        client,
        _pdf(["fasting glucose 8.4 mmol/L 70 - 99"]),
        "alias-conversion.pdf",
    )
    converted_rows = _verify_rows(client, conversion_id, conversion_report)
    converted = converted_rows["fasting_glucose"]
    assert converted["test_name"] == tests["fasting_glucose"].name
    assert converted["value"] == pytest.approx(8.4)
    assert converted["unit"] == "mmol/L"
    assert converted["normalized_value"] == pytest.approx(8.4 * conversion.multiplier)
    assert converted["normalized_unit"] == "mg/dL"
    assert converted["unit_conversion"] == "mmol/L to mg/dL"
    converted_analysis = _analyze(client, conversion_id, "elevated_fasting_glucose")
    assert converted_analysis["result"]["risk_level"] == "elevated"
    assert converted_analysis["result"]["abnormal_markers"][0]["value"] == pytest.approx(
        8.4 * conversion.multiplier
    )

    low_id, low_report = _upload_and_extract(
        client,
        _pdf(["Fasting Blood Glucose 52 mg/dL 70 - 99"]),
        "low-glucose.pdf",
    )
    low_rows = _verify_rows(client, low_id, low_report)
    assert low_rows["fasting_glucose"]["value"] == pytest.approx(52)
    hypoglycemia = _analyze(client, low_id, "hypoglycemia_alert")["result"]
    assert hypoglycemia["risk_level"] == "elevated"
    assert hypoglycemia["abnormal_markers"][0]["flag"] == "low"
    elevated_glucose = _analyze(client, low_id, "elevated_fasting_glucose")["result"]
    assert elevated_glucose["risk_level"] == "normal"
    assert elevated_glucose["abnormal_markers"] == []
    assert elevated_glucose["triggered_rules"] == []

    normal_id, normal_report = _upload_and_extract(
        client,
        _pdf(["Fasting Blood Glucose 88 mg/dL 70 - 99"]),
        "normal-glucose.pdf",
    )
    _verify_rows(client, normal_id, normal_report)
    normal_analysis = _analyze(client, normal_id, "elevated_fasting_glucose")
    assert normal_analysis["result"]["risk_level"] == "normal"

    history = client.get("/api/v1/reports")
    assert history.status_code == 200
    assert normal_id in {row["id"] for row in history.json()}
    detail = client.get(f"/api/v1/reports/{panel_id}")
    assert detail.status_code == 200
    assert detail.json()["status"] == "analyzed_prolog"
    assert all(row["verified"] for row in detail.json()["tests"])
    saved = client.get(f"/api/v1/reports/{panel_id}/analysis")
    assert saved.status_code == 200
    assert saved.json()["result"]["disease_code"] == "thrombocytopenia"
    assert saved.json()["engine_label"] == "SWI-Prolog Expert Screening"


def test_swi_path_falls_back_to_path_executable(monkeypatch):
    monkeypatch.setenv("SWIPL_PATH", r"C:\Program Files\swipl\bin\swipl.exe")
    monkeypatch.setattr(
        "app.prolog_integration.prolog_runner.shutil.which",
        lambda candidate: "/usr/bin/swipl" if candidate == "swipl" else None,
    )

    assert _resolve_swipl() == "/usr/bin/swipl"
