import shutil
import subprocess
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.v1.router import router
from app.database.base import Base
from app.database.catalog_seed import seed_catalog
from app.database.session import get_db
from app.models import (
    Disease,
    DiseaseTest,
    MedicalTest,
    Report,
    ReportTest,
    SeedFinding,
    UnitConversion,
)
from app.prolog_integration import fact_syncer
from app.prolog_integration.fact_syncer import sync_db_to_prolog_facts
from app.prolog_integration.prolog_runner import _resolve_swipl


def _swipl_available() -> bool:
    executable = _resolve_swipl()
    if executable == "swipl" and not shutil.which(executable):
        return False
    try:
        subprocess.run(
            [executable, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return True


@pytest.fixture
def prolog_api(monkeypatch, tmp_path):
    if not _swipl_available():
        pytest.skip("SWI-Prolog is required for this integration test.")
    monkeypatch.setenv("USE_MOCK_PROLOG", "false")
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    facts_path = tmp_path / "db_synced_facts.pl"
    monkeypatch.setattr(fact_syncer, "FACTS_PATH", facts_path)
    with test_session() as db:
        seed_catalog(db)
        sync_db_to_prolog_facts(db)

    def override_db():
        db = test_session()
        try:
            yield db
        finally:
            db.close()

    app = FastAPI()
    app.include_router(router, prefix="/api/v1")
    app.dependency_overrides[get_db] = override_db
    with TestClient(app) as client:
        yield client, test_session, facts_path
    app.dependency_overrides.clear()
    engine.dispose()


def _create_report(test_session, disease_code: str, rows: list[dict]) -> int:
    with test_session() as db:
        report = Report(
            original_filename="verified-lab-results.pdf",
            stored_filename=f"{disease_code}-{id(rows)}.pdf",
            disease_code=disease_code,
        )
        db.add(report)
        db.flush()
        db.add_all(
            ReportTest(
                report_id=report.id,
                test_name=row["test_name"],
                test_code=row["test_code"],
                value=row["value"],
                unit=row["unit"],
                verified=True,
            )
            for row in rows
        )
        db.commit()
        return report.id


def test_fact_sync_matches_the_database_catalog(prolog_api):
    _, test_session, facts_path = prolog_api
    with test_session() as db:
        db.add(
            MedicalTest(
                code="unranged_test",
                name="Unranged Test",
                canonical_unit="units",
            )
        )
        db.commit()
        disease_count = db.query(Disease).count()
        test_count = db.query(MedicalTest).count()
        mapping_count = db.query(DiseaseTest).count()
        assert sync_db_to_prolog_facts(db) == facts_path

    facts = facts_path.read_text(encoding="utf-8")
    assert sum(line.startswith("db_disease(") for line in facts.splitlines()) == disease_count
    assert sum(line.startswith("db_test(") for line in facts.splitlines()) == test_count
    assert sum(line.startswith("db_disease_test(") for line in facts.splitlines()) == mapping_count
    assert "db_disease('anemia_indicator', 'Anemia Indicator')." in facts
    assert "db_disease_direction('anemia_indicator', 'low')." in facts
    assert "db_test('hemoglobin', 'Hemoglobin', 'g/dL', 11.6, 16.6)." in facts
    assert "db_test('unranged_test', 'Unranged Test', 'units', none, none)." in facts
    assert "db_disease_test('anemia_indicator', 'hemoglobin', true)." in facts


def test_verified_low_hemoglobin_and_rbc_invoke_anemia_rule(prolog_api):
    client, test_session, _ = prolog_api
    report_id = _create_report(
        test_session,
        "anemia_indicator",
        [
            {
                "test_code": "hemoglobin",
                "test_name": "Hemoglobin",
                "value": 7.0,
                "unit": "g/dL",
            },
            {
                "test_code": "rbc",
                "test_name": "Red Blood Cells (RBC)",
                "value": 2.7,
                "unit": "million cells/uL",
            },
        ],
    )

    response = client.post(
        f"/api/v1/reports/{report_id}/analysis",
        json={"disease_code": "anemia_indicator", "age": 42, "sex": "female"},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    result = body["result"]
    assert body["engine_label"] == "SWI-Prolog Expert Screening"
    assert result["engine_mode"] == "swi-prolog"
    assert result["risk_level"] == "elevated"
    assert any(
        rule["rule_id"] == "ANEMIA-LOW-HEMOGLOBIN-AND-RBC"
        for rule in result["triggered_rules"]
    )
    assert {marker["test_code"] for marker in result["abnormal_markers"]} >= {
        "hemoglobin",
        "rbc",
    }


def test_manually_added_verified_hemoglobin_is_persisted_and_analyzed(prolog_api):
    client, test_session, _ = prolog_api
    with test_session() as db:
        report = Report(
            original_filename="manual-entry.pdf",
            stored_filename="manual-entry-empty.pdf",
            disease_code="anemia_indicator",
        )
        db.add(report)
        db.commit()
        report_id = report.id
        assert db.query(ReportTest).filter(ReportTest.report_id == report_id).count() == 0

    added = client.post(
        f"/api/v1/reports/{report_id}/tests",
        json={
            "raw_name": "Hemoglobin",
            "test_code": "hemoglobin",
            "value": 9.5,
            "unit": "g/dL",
            "verified": True,
        },
    )

    assert added.status_code == 201, added.text
    saved_row = added.json()
    assert isinstance(saved_row["id"], int)
    assert saved_row["test_code"] == "hemoglobin"
    assert saved_row["verified"] is True
    assert saved_row["value"] == 9.5
    assert saved_row["normalized_value"] == 9.5
    assert saved_row["normalized_unit"] == "g/dL"
    with test_session() as db:
        persisted = db.query(ReportTest).filter(ReportTest.report_id == report_id).one()
        assert persisted.verified is True
        assert persisted.normalized_value == 9.5

    analyzed = client.post(
        f"/api/v1/reports/{report_id}/analysis",
        json={"disease_code": "anemia_indicator", "sex": "female"},
    )

    assert analyzed.status_code == 200, analyzed.text
    result = analyzed.json()["result"]
    assert result["verified_rows_included"] == 1
    assert result["missing_test_codes"] == []
    assert not any(
        item["test_code"] == "hemoglobin"
        for item in result["missing_required_tests"]
    )
    assert result["risk_level"] == "elevated"
    assert any(
        marker["test_code"] == "hemoglobin" and marker["flag"] == "low"
        for marker in result["abnormal_markers"]
    )


def test_unruled_database_disease_uses_reference_range_fallback(prolog_api):
    client, test_session, facts_path = prolog_api
    with test_session() as db:
        db.add(
            MedicalTest(
                code="custom_marker",
                name="Custom Marker",
                canonical_unit="units",
            )
        )
        db.add(
            Disease(
                code="custom_reference_disease",
                name="Custom Reference Disease",
                description="Database-only screening fixture.",
                active=True,
            )
        )
        db.flush()
        db.add(
            DiseaseTest(
                disease_code="custom_reference_disease",
                test_code="custom_marker",
            )
        )
        db.add(
            SeedFinding(
                seed_key="custom_reference_disease|custom_marker|5|10",
                code="custom_reference_disease",
                source_test_code="custom_marker",
                test_code="custom_marker",
                test_name="Custom Marker",
                unit="units",
                low=5,
                high=10,
                sex=None,
                direction="high",
            )
        )
        db.add(
            UnitConversion(
                test_code="custom_marker",
                from_unit="double-units",
                to_unit="units",
                multiplier=2,
                offset=0,
            )
        )
        db.commit()
        sync_db_to_prolog_facts(db)

    assert "db_test('custom_marker', 'Custom Marker', 'units', 5, 10)." in facts_path.read_text(
        encoding="utf-8"
    )
    assert "db_unit_conversion('custom_marker', 'double-units', 'units', 2, 0)." in facts_path.read_text(
        encoding="utf-8"
    )
    report_id = _create_report(
        test_session,
        "custom_reference_disease",
        [
            {
                "test_code": "custom_marker",
                "test_name": "Custom Marker",
                "value": 6,
                "unit": "double-units",
            }
        ],
    )
    response = client.post(
        f"/api/v1/reports/{report_id}/analysis",
        json={"disease_code": "custom_reference_disease"},
    )

    assert response.status_code == 200, response.text
    result = response.json()["result"]
    assert result["engine_mode"] == "swi-prolog"
    assert result["risk_level"] == "elevated"
    assert result["triggered_rules"][0]["rule_id"] == "DB-FALLBACK-REFERENCE-RANGE"
    assert result["abnormal_markers"][0]["flag"] == "high"
    assert result["abnormal_markers"][0]["value"] == 12
    assert result["abnormal_markers"][0]["unit"] == "units"


def test_missing_required_catalog_tests_are_reported(prolog_api):
    client, test_session, _ = prolog_api
    report_id = _create_report(
        test_session,
        "anemia_indicator",
        [
            {
                "test_code": "rbc",
                "test_name": "Red Blood Cells (RBC)",
                "value": 4.5,
                "unit": "million cells/uL",
            }
        ],
    )
    response = client.post(
        f"/api/v1/reports/{report_id}/analysis",
        json={"disease_code": "anemia_indicator"},
    )

    assert response.status_code == 200, response.text
    result = response.json()["result"]
    assert result["risk_level"] == "incomplete_data"
    assert result["missing_required_tests"] == [
        {"test_code": "hemoglobin", "test_name": "Hemoglobin"}
    ]
    assert result["missing_test_codes"] == ["hemoglobin"]


def test_result_at_reference_boundary_is_borderline(prolog_api):
    client, test_session, _ = prolog_api
    report_id = _create_report(
        test_session,
        "elevated_fasting_glucose",
        [
            {
                "test_code": "fasting_glucose",
                "test_name": "Fasting Blood Glucose",
                "value": 70,
                "unit": "mg/dL",
            }
        ],
    )
    response = client.post(
        f"/api/v1/reports/{report_id}/analysis",
        json={"disease_code": "elevated_fasting_glucose"},
    )

    assert response.status_code == 200, response.text
    assert response.json()["result"]["risk_level"] == "borderline"
