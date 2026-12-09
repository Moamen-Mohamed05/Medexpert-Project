from pathlib import Path

from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload

from app.core.config import UPLOAD_DIR
from app.models import Report, ReportTest
from app.ocr.pipeline import extract_document
from app.ocr.unit_converter import normalize_unit
from app.services.catalog_service import get_ocr_catalog


def normalize_report_test(db: Session, row: ReportTest) -> None:
    if row.value is None:
        row.normalized_value = None
        row.normalized_unit = None
        row.unit_conversion = None
        row.unit_warning = None
        return

    test_mapping, unit_conversions = get_ocr_catalog(db)
    normalized = normalize_unit(
        row.test_code,
        row.value,
        row.unit,
        test_mapping,
        unit_conversions,
    )
    row.normalized_value = normalized["value"]
    row.normalized_unit = normalized["unit"]
    row.unit_conversion = normalized.get("conversion")
    row.unit_warning = normalized.get("warning")


def get_report(db: Session, report_id: int) -> Report:
    report = db.query(Report).options(selectinload(Report.tests), selectinload(Report.analysis)).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found.")
    return report


def process_report(db: Session, report: Report) -> Report:
    report.status = "processing"
    db.commit()
    try:
        data = (UPLOAD_DIR / report.stored_filename).read_bytes()
        test_mapping, unit_conversions = get_ocr_catalog(db)
        result = extract_document(
            data,
            Path(report.stored_filename).suffix,
            test_mapping,
            unit_conversions,
        )
    except Exception as error:
        report.status = "failed"
        db.commit()
        raise HTTPException(status_code=422, detail=f"OCR processing failed: {error}") from error
    report.tests.clear()
    for row in result["rows"]:
        test_data = dict(row)
        test_data["value"] = test_data.pop("raw_value", test_data["value"])
        test_data["unit"] = test_data.pop("raw_unit", test_data["unit"])
        report_test = ReportTest(report_id=report.id, **test_data)
        normalize_report_test(db, report_test)
        report.tests.append(report_test)
    report.status = "needs_review" if result["rows"] else "no_rows_found"
    db.commit()
    return get_report(db, report.id)
