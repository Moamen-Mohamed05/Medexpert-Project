from io import BytesIO

import fitz
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from PIL import Image, ImageDraw, ImageFont
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.v1 import reports as reports_api
from app.api.v1.router import router
from app.database.base import Base
from app.database.catalog_seed import seed_catalog
from app.database.session import get_db
from app.models import Disease, DiseaseTest, MedicalTest, TestAlias, UnitConversion
from app.services import report_service


@pytest.fixture
def api_fixture(monkeypatch, tmp_path):
    monkeypatch.setenv("USE_MOCK_PROLOG", "true")
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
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

    with TestClient(app) as client:
        yield client, test_session

    app.dependency_overrides.clear()
    engine.dispose()


def _image_bytes(
    test_name: str,
    unit: str,
    mode: str = "RGB",
    image_format: str | None = None,
) -> bytes:
    image = Image.new("RGB", (1600, 320), "white")
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 54)
    except OSError:
        font = ImageFont.load_default(size=54)
    text = f"{test_name} 96 {unit} 70 - 99"
    ImageDraw.Draw(image).text((40, 100), text, fill="black", font=font)
    if mode == "RGBA":
        image = image.convert("RGBA")
    elif mode == "L":
        image = image.convert("L")
    stream = BytesIO()
    selected_format = image_format or ("JPEG" if mode == "L" else "PNG")
    options = {"quality": 96} if selected_format in {"JPEG", "WEBP"} else {}
    image.save(stream, format=selected_format, **options)
    return stream.getvalue()


def _documents(test_name: str, unit: str) -> list[tuple[str, bytes, str]]:
    text = f"{test_name} 96 {unit} 70 - 99"
    document = fitz.open()
    document.new_page().insert_text((50, 80), text, fontsize=18)
    text_pdf = document.tobytes()
    document.close()

    image = _image_bytes(test_name, unit)
    scanned_pdf = fitz.open()
    page = scanned_pdf.new_page(width=800, height=160)
    page.insert_image(fitz.Rect(0, 0, 800, 160), stream=image)
    scanned_pdf_bytes = scanned_pdf.tobytes()
    scanned_pdf.close()

    rgba_png = _image_bytes(test_name, unit, mode="RGBA")
    grayscale_jpeg = _image_bytes(test_name, unit, mode="L")
    formats = [
        ("selectable.pdf", text_pdf, "application/pdf"),
        ("scanned.pdf", scanned_pdf_bytes, "application/pdf"),
        ("png-content.jpg", rgba_png, "image/jpeg"),
        ("report.jpg", grayscale_jpeg, "image/jpeg"),
        ("report.bmp", _image_bytes(test_name, unit, image_format="BMP"), "image/bmp"),
        ("report.gif", _image_bytes(test_name, unit, image_format="GIF"), "image/gif"),
        ("report.tiff", _image_bytes(test_name, unit, image_format="TIFF"), "image/tiff"),
        ("report.webp", _image_bytes(test_name, unit, image_format="WEBP"), "image/webp"),
    ]
    return formats


def test_seed_catalog_and_multiformat_ocr_analysis_end_to_end(api_fixture):
    pytest.importorskip("paddleocr")
    client, test_session = api_fixture

    with test_session() as db:
        expected_diseases = {
            disease.code: {
                "code": disease.code,
                "name": disease.name,
                "description": disease.description,
                "required_test_codes": sorted(
                    row.test_code
                    for row in db.query(DiseaseTest)
                    .filter(DiseaseTest.disease_code == disease.code)
                    .all()
                ),
            }
            for disease in db.query(Disease).filter(Disease.active.is_(True)).all()
        }
        expected_tests = {
            test.code: test
            for test in db.query(MedicalTest).all()
        }
        expected_units = {code: {test.canonical_unit} for code, test in expected_tests.items()}
        for conversion in db.query(UnitConversion).all():
            expected_units[conversion.test_code].update(
                (conversion.from_unit, conversion.to_unit)
            )
        expected_aliases = {
            (alias.test_code, alias.alias)
            for alias in db.query(TestAlias).all()
        }
        alias_owners = {}
        for code, test in expected_tests.items():
            for name in (code.replace("_", " "), test.name):
                normalized = " ".join(name.casefold().split())
                alias_owners.setdefault(normalized, set()).add(code)
        for code, alias in expected_aliases:
            for name in (alias, alias.replace("_", " ")):
                normalized = " ".join(name.casefold().split())
                alias_owners.setdefault(normalized, set()).add(code)

    diseases = client.get("/api/v1/diseases")
    assert diseases.status_code == 200
    assert {item["code"]: item for item in diseases.json()} == expected_diseases

    tests = client.get("/api/v1/tests")
    assert tests.status_code == 200
    test_catalog = {item["test_code"]: item for item in tests.json()}
    assert set(test_catalog) == set(expected_tests)
    for code, test in expected_tests.items():
        expected_supported_units = [
            test.canonical_unit,
            *sorted(expected_units[code] - {test.canonical_unit}),
        ]
        assert test_catalog[code] == {
            "test_code": code,
            "name": test.name,
            "supported_units": expected_supported_units,
        }

    glucose = next(
        item
        for item in test_catalog.values()
        if item["name"] == "Fasting Blood Glucose"
    )
    glucose_code = glucose["test_code"]
    alias_test_code, alias_name = next(
        (code, alias)
        for code, alias in sorted(expected_aliases)
        if alias_owners[" ".join(alias.casefold().split())] == {code}
    )
    suggestion = client.get("/api/v1/tests/suggest", params={"q": alias_name})
    assert suggestion.status_code == 200
    assert suggestion.json()["test_code"] == alias_test_code
    unit = expected_tests[glucose_code].canonical_unit
    matching_disease = next(
        disease
        for disease in expected_diseases.values()
        if glucose_code in disease["required_test_codes"]
    )
    missing_test_disease = next(
        disease
        for disease in expected_diseases.values()
        if glucose_code not in disease["required_test_codes"]
    )

    for filename, data, content_type in _documents(glucose["name"], unit):
        uploaded = client.post(
            "/api/v1/reports",
            data={"disease_code": missing_test_disease["code"]},
            files={"file": (filename, data, content_type)},
        )
        assert uploaded.status_code == 201
        report = uploaded.json()
        assert report["disease_code"] == missing_test_disease["code"]

        extracted = client.post(f"/api/v1/reports/{report['id']}/ocr")
        assert extracted.status_code == 200, extracted.text
        assert extracted.json()["status"] == "needs_review", filename
        assert len(extracted.json()["tests"]) == 1, filename
        row = extracted.json()["tests"][0]
        assert row["test_code"] == glucose_code
        assert row["unit"] == unit
        assert row["value"] == pytest.approx(96)

        rejected = client.post(
            f"/api/v1/reports/{report['id']}/analysis",
            json={"disease_code": missing_test_disease["code"]},
        )
        assert rejected.status_code == 409

        verified = client.patch(
            f"/api/v1/reports/{report['id']}/tests/{row['id']}",
            json={"verified": True},
        )
        assert verified.status_code == 200
        assert verified.json()["verified"] is True

        analysis = client.post(
            f"/api/v1/reports/{report['id']}/analysis",
            json={"disease_code": missing_test_disease["code"]},
        )
        assert analysis.status_code == 200
        expected_missing = sorted(
            set(missing_test_disease["required_test_codes"]) - {glucose_code}
        )
        assert analysis.json()["result"]["missing_test_codes"] == expected_missing
        assert analysis.json()["result"]["verified_row_count"] == 1
        assert client.get(f"/api/v1/reports/{report['id']}/analysis").json() == analysis.json()

        if filename == "selectable.pdf":
            matching_analysis = client.post(
                f"/api/v1/reports/{report['id']}/analysis",
                json={"disease_code": matching_disease["code"]},
            )
            assert matching_analysis.status_code == 200
            assert matching_analysis.json()["result"]["missing_test_codes"] == sorted(
                set(matching_disease["required_test_codes"]) - {glucose_code}
            )


def test_upload_detects_supported_content_despite_extension_and_mime_type(api_fixture):
    client, _ = api_fixture
    pdf = fitz.open()
    pdf.new_page().insert_text((50, 80), "Fasting Blood Glucose 96 mg/dL 70 - 99")
    data = pdf.tobytes()
    pdf.close()

    response = client.post(
        "/api/v1/reports",
        files={"file": ("report.docx", data, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")},
    )

    assert response.status_code == 201
    extracted = client.post(f"/api/v1/reports/{response.json()['id']}/ocr")
    assert extracted.status_code == 200
    assert extracted.json()["tests"][0]["test_code"] == "fasting_glucose"


def test_upload_rejects_unrecognized_content(api_fixture):
    client, _ = api_fixture

    response = client.post(
        "/api/v1/reports",
        files={"file": ("document.docx", b"not an image or PDF", "application/octet-stream")},
    )

    assert response.status_code == 415
    assert "supported PDF or image format" in response.json()["detail"]


def test_upload_rejects_unknown_disease_selection(api_fixture):
    client, _ = api_fixture

    response = client.post(
        "/api/v1/reports",
        data={"disease_code": "not-in-the-seed-catalog"},
        files={"file": ("lab.pdf", b"%PDF-1.7 data", "application/pdf")},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Unknown disease selection."


def test_corrupt_image_is_rejected_without_crashing_server(api_fixture):
    client, _ = api_fixture

    response = client.post(
        "/api/v1/reports",
        files={"file": ("corrupt.png", b"\x89PNG\r\n\x1a\nnot an image", "image/png")},
    )
    assert response.status_code == 415
    assert "supported PDF or image format" in response.json()["detail"]


def test_corrupt_pdf_fails_ocr_without_crashing_server(api_fixture):
    client, _ = api_fixture

    uploaded = client.post(
        "/api/v1/reports",
        files={"file": ("corrupt.pdf", b"%PDF-1.7\nnot a PDF document", "application/pdf")},
    )
    assert uploaded.status_code == 201
    response = client.post(f"/api/v1/reports/{uploaded.json()['id']}/ocr")

    assert response.status_code == 422
    assert "OCR processing failed" in response.json()["detail"]
    assert client.get(f"/api/v1/reports/{uploaded.json()['id']}").json()["status"] == "failed"


def test_blank_image_returns_no_rows_through_api(api_fixture):
    pytest.importorskip("paddleocr")
    client, _ = api_fixture
    image = Image.new("RGBA", (120, 80), "white")
    stream = BytesIO()
    image.save(stream, format="PNG")

    uploaded = client.post(
        "/api/v1/reports",
        files={"file": ("blank.png", stream.getvalue(), "image/png")},
    )
    assert uploaded.status_code == 201

    extracted = client.post(f"/api/v1/reports/{uploaded.json()['id']}/ocr")

    assert extracted.status_code == 200
    assert extracted.json()["status"] == "no_rows_found"
    assert extracted.json()["tests"] == []
