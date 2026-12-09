import pytest
import fitz
import numpy as np
from fastapi import HTTPException

from app.ocr.pipeline import extract_document
from app.core.security import validate_upload
from app.ocr.image_preprocessor import preprocess_image
from app.ocr.parser import parse_lab_rows
from app.ocr.test_mapper import map_test_name
from app.ocr.paddle_engine import cluster_lines, recognize
from app.prolog_integration.prolog_runner import ScreeningRequest, run_screening


def test_parser_extracts_row_and_preserves_ocr_confidence():
    rows = parse_lab_rows([{"text": "Fasting Blood Glucose 96 mg/dL 70 - 99", "confidence": 0.87}])

    assert len(rows) == 1
    assert rows[0]["test_code"] == "fasting_glucose"
    assert rows[0]["value"] == 96
    assert rows[0]["unit"] == "mg/dL"
    assert rows[0]["reference_range"] == "70 - 99"
    assert rows[0]["confidence"] == pytest.approx(0.87)
    assert rows[0]["verified"] is False


def test_supported_unit_conversion_is_explicit_and_unknown_units_are_not_converted():
    mapping = {
        "fasting_glucose": {
            "name": "Fasting Blood Glucose",
            "canonical_unit": "mg/dL",
            "supported_units": ["mg/dL", "mmol/L"],
            "aliases": ["Fasting Blood Glucose"],
        }
    }
    conversions = {("fasting_glucose", "mmol/l"): ("mg/dL", 18.0182, 0)}
    converted = parse_lab_rows(
        [{"text": "Fasting Blood Glucose 5 mmol/L", "confidence": 0.9}],
        mapping,
        conversions,
    )[0]
    unsupported = parse_lab_rows(
        [{"text": "Fasting Blood Glucose 5 bananas", "confidence": 0.9}],
        mapping,
        conversions,
    )[0]

    assert converted["unit"] == "mg/dL"
    assert converted["value"] == pytest.approx(90.091)
    assert converted["unit_conversion"] == "mmol/L to mg/dL"
    assert unsupported["unit"] == "bananas"
    assert unsupported["unit_warning"]


def test_paddle_fragments_on_same_baseline_are_clustered_in_reading_order():
    lines = cluster_lines([
        {"bbox": [[55, 10], [80, 10], [80, 20], [55, 20]], "text": "96", "confidence": 0.9},
        {"bbox": [[10, 11], [50, 11], [50, 21], [10, 21]], "text": "Glucose", "confidence": 0.8},
        {"bbox": [[10, 36], [40, 36], [40, 46], [10, 46]], "text": "Next", "confidence": 0.7},
    ])

    assert lines[0]["text"] == "Glucose 96"
    assert lines[0]["confidence"] == pytest.approx(0.85)
    assert lines[1]["text"] == "Next"


def test_paddle_v3_result_objects_are_clustered_in_reading_order(monkeypatch):
    from types import SimpleNamespace

    class Engine:
        def predict(self, image):
            return [
                SimpleNamespace(
                    res={
                        "rec_texts": ["96", "Glucose"],
                        "rec_scores": [0.9, 0.8],
                        "dt_polys": [
                            [[55, 10], [80, 10], [80, 20], [55, 20]],
                            [[10, 11], [50, 11], [50, 21], [10, 21]],
                        ],
                    }
                )
            ]

    monkeypatch.setattr("app.ocr.paddle_engine.get_engine", lambda: Engine())

    lines = recognize(np.zeros((40, 100), dtype=np.uint8))

    assert lines == [{"text": "Glucose 96", "confidence": pytest.approx(0.85)}]


def test_paddle_v2_legacy_results_are_still_supported(monkeypatch):
    class Engine:
        def ocr(self, image, cls=True):
            assert cls is True
            return [[
                ([[10, 10], [50, 10], [50, 20], [10, 20]], ("Glucose", 0.8)),
                ([[55, 10], [80, 10], [80, 20], [55, 20]], ("96", 0.9)),
            ]]

    monkeypatch.setattr("app.ocr.paddle_engine.get_engine", lambda: Engine())

    lines = recognize(np.zeros((40, 100), dtype=np.uint8))

    assert lines == [{"text": "Glucose 96", "confidence": pytest.approx(0.85)}]


def test_unknown_alias_returns_suggestions_without_auto_mapping():
    result = map_test_name("glucos")

    assert result["test_code"] is None
    assert result["suggestions"]
    assert all(item["test_code"] != "glucose" for item in result["suggestions"])
    assert any(item["test_code"] == "fasting_glucose" for item in result["suggestions"])


def test_mock_engine_counts_only_provided_verified_rows_and_reports_missing_codes(monkeypatch):
    monkeypatch.setenv("USE_MOCK_PROLOG", "true")
    result = run_screening(ScreeningRequest(
        disease_code="demo",
        required_test_codes=["glucose", "hba1c"],
        verified_rows=[{"test_code": "glucose", "value": 95}],
    ))

    assert result["status"] == "mock_only"
    assert result["missing_test_codes"] == ["hba1c"]
    assert result["verified_row_count"] == 1
    assert "diagnosis" not in result


def test_upload_validation_detects_pdf_and_rejects_unknown_content():
    assert validate_upload("report.pdf", "application/pdf", b"%PDF-1.7 data") == ".pdf"
    with pytest.raises(HTTPException) as error:
        validate_upload("report.pdf", "application/pdf", b"not a document")
    assert error.value.status_code == 415


@pytest.mark.parametrize(
    ("image_format", "filename", "content_type", "expected_suffix"),
    [
        ("BMP", "report.bmp", "image/bmp", ".bmp"),
        ("GIF", "report.gif", "image/gif", ".gif"),
        ("JPEG", "report.jpg", "image/jpeg", ".jpg"),
        ("JPEG2000", "report.jp2", "image/jp2", ".jp2"),
        ("PNG", "report.jpg", "image/jpeg", ".png"),
        ("TIFF", "report.tiff", "image/tiff", ".tiff"),
        ("WEBP", "report.jpeg", "image/jpeg", ".webp"),
    ],
)
def test_upload_validation_detects_image_format_from_content(
    image_format,
    filename,
    content_type,
    expected_suffix,
):
    from io import BytesIO
    from PIL import Image, ImageDraw

    stream = BytesIO()
    Image.new("RGB", (4, 4), "white").save(stream, format=image_format)

    assert validate_upload(filename, content_type, stream.getvalue()) == expected_suffix


def test_text_pdf_routes_through_text_extraction_without_ocr():
    document = fitz.open()
    page = document.new_page()
    page.insert_text((50, 80), "Fasting Blood Glucose 96 mg/dL 70 - 99")
    data = document.tobytes()
    document.close()

    extracted = extract_document(data, ".pdf")

    assert extracted["source"] == "pdf_text"
    assert extracted["rows"][0]["test_code"] == "fasting_glucose"
    assert extracted["rows"][0]["confidence"] == 1.0


@pytest.mark.parametrize(
    "image",
    [
        np.full((80, 320), 255, dtype=np.uint8),
        np.full((80, 320, 1), 255, dtype=np.uint8),
        np.full((80, 320, 3), 255, dtype=np.uint8),
        np.full((80, 320, 4), 255, dtype=np.uint8),
        np.full((1, 1, 3), 255, dtype=np.uint8),
    ],
)
def test_image_preprocessor_accepts_supported_channels_and_small_images(image):
    processed = preprocess_image(image)

    assert processed.shape == image.shape[:2]
    assert processed.dtype == np.uint8


def test_blank_image_returns_no_rows_without_running_ocr(monkeypatch):
    from io import BytesIO
    from unittest.mock import Mock
    from PIL import Image, ImageDraw
    import app.ocr.pipeline as pipeline

    image = Image.new("RGBA", (1, 1), "white")
    stream = BytesIO()
    image.save(stream, format="PNG")
    monkeypatch.setattr(pipeline, "recognize", Mock(return_value=[]))

    extracted = extract_document(stream.getvalue(), ".png")

    assert extracted["source"] == "image_ocr"
    assert extracted["rows"] == []
    assert not pipeline.recognize.called


def test_scanned_pdf_falls_back_to_ocr_when_no_selectable_rows_exist(monkeypatch):
    from io import BytesIO
    from unittest.mock import Mock
    from PIL import Image, ImageDraw
    import app.ocr.pipeline as pipeline

    image = Image.new("RGB", (200, 80), "white")
    ImageDraw.Draw(image).rectangle((5, 5, 10, 10), fill="black")
    image_stream = BytesIO()
    image.save(image_stream, format="PNG")
    document = fitz.open()
    page = document.new_page(width=200, height=80)
    page.insert_image(fitz.Rect(0, 0, 200, 80), stream=image_stream.getvalue())
    data = document.tobytes()
    document.close()
    monkeypatch.setattr(
        pipeline,
        "recognize",
        Mock(return_value=[{
            "text": "Fasting Blood Glucose 96 mg/dL 70 - 99",
            "confidence": 0.9,
        }]),
    )

    extracted = extract_document(data, ".pdf")

    assert extracted["source"] == "pdf_ocr"
    assert extracted["rows"][0]["test_code"] == "fasting_glucose"


def test_multiframe_tiff_runs_ocr_on_each_frame(monkeypatch):
    from io import BytesIO
    from unittest.mock import Mock
    from PIL import Image, ImageDraw
    import app.ocr.pipeline as pipeline

    first = Image.new("RGB", (320, 100), "white")
    second = first.copy()
    ImageDraw.Draw(second).text((8, 24), "Fasting Blood Glucose 96 mg/dL 70 - 99", fill="black")
    stream = BytesIO()
    first.save(stream, format="TIFF", save_all=True, append_images=[second])
    recognize = Mock(return_value=[
        {"text": "Fasting Blood Glucose 96 mg/dL 70 - 99", "confidence": 0.9},
    ])
    monkeypatch.setattr(pipeline, "recognize", recognize)

    extracted = extract_document(stream.getvalue(), ".tiff")

    assert recognize.call_count == 1
    assert len(extracted["rows"]) == 1
    assert extracted["rows"][0]["test_code"] == "fasting_glucose"
