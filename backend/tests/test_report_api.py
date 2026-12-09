from fastapi import FastAPI
from fastapi.testclient import TestClient
import fitz
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.v1 import reports as reports_api
from app.api.v1.router import router
from app.database.base import Base
from app.database.catalog_seed import seed_catalog
from app.database.session import get_db
from app.database.migrations import migrate_report_test_normalized_columns
from app.services import report_service


def test_existing_report_test_table_gets_normalized_columns():
    engine = create_engine("sqlite://")
    try:
        with engine.begin() as connection:
            connection.execute(text("CREATE TABLE report_tests (id INTEGER PRIMARY KEY)"))

        migrate_report_test_normalized_columns(engine)
        migrate_report_test_normalized_columns(engine)

        columns = {column["name"] for column in inspect(engine).get_columns("report_tests")}
        assert {"normalized_value", "normalized_unit"} <= columns
    finally:
        engine.dispose()


def test_report_upload_verification_and_mock_analysis(monkeypatch, tmp_path):
    monkeypatch.setenv("USE_MOCK_PROLOG", "true")
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    with test_session() as db:
        seed_catalog(db)

    def override_db():
        db = test_session()
        try:
            yield db
        finally:
            db.close()

    app = FastAPI()
    app.include_router(router, prefix="/api/v1")
    app.dependency_overrides[get_db] = override_db
    monkeypatch.setattr(reports_api, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(report_service, "UPLOAD_DIR", tmp_path)
    client = TestClient(app)
    try:
        pdf = fitz.open()
        pdf.new_page().insert_text((50, 80), "Fasting Blood Glucose 96 mg/dL 70 - 99")
        pdf_bytes = pdf.tobytes()
        pdf.close()
        upload = client.post(
            "/api/v1/reports",
            files={"file": ("lab.pdf", pdf_bytes, "application/pdf")},
        )
        assert upload.status_code == 201
        report_id = upload.json()["id"]

        extracted = client.post(f"/api/v1/reports/{report_id}/ocr")
        assert extracted.status_code == 200
        assert extracted.json()["status"] == "needs_review"
        assert extracted.json()["tests"][0]["test_code"] == "fasting_glucose"
        test_id = extracted.json()["tests"][0]["id"]
        response = client.post(
            f"/api/v1/reports/{report_id}/analysis",
            json={"disease_code": "elevated_fasting_glucose"},
        )
        assert response.status_code == 409

        verified = client.patch(f"/api/v1/reports/{report_id}/tests/{test_id}", json={"verified": True})
        assert verified.status_code == 200
        analysis = client.post(
            f"/api/v1/reports/{report_id}/analysis",
            json={"disease_code": "elevated_fasting_glucose"},
        )
        assert analysis.status_code == 200
        assert analysis.json()["result"]["verified_row_count"] == 1
        assert analysis.json()["result"]["missing_test_codes"] == []
        assert analysis.json()["engine_label"] == "[MOCK ENGINE — AWAITING SWI-PROLOG]"

        updated = client.patch(f"/api/v1/reports/{report_id}/tests/{test_id}", json={"verified": False})
        assert updated.status_code == 200
        assert client.get(f"/api/v1/reports/{report_id}").json()["status"] == "needs_review"
        assert client.get(f"/api/v1/reports/{report_id}/analysis").status_code == 404
    finally:
        app.dependency_overrides.clear()
        client.close()
        engine.dispose()
