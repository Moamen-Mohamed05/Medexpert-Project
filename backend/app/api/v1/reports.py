import json

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.config import UPLOAD_DIR
from app.core.security import private_filename, read_validated_upload
from app.database.session import get_db
from app.models import Report, ReportTest
from app.schemas.report import ReportOut, ReportTestCreate, ReportTestOut, ReportTestPatch, ReportTestUpdate
from app.services.catalog_service import get_seed_disease
from app.services.report_service import get_report, normalize_report_test, process_report

router = APIRouter(prefix="/reports", tags=["reports"])


def invalidate_analysis(report: Report) -> None:
    report.analysis = None
    report.status = "needs_review"


def normalize_disease_codes(
    disease_codes: list[str] | None,
    disease_code: str | None,
) -> list[str]:
    values = disease_codes or ([disease_code] if disease_code else [])
    if len(values) == 1 and values[0].strip().startswith("["):
        try:
            decoded = json.loads(values[0])
        except json.JSONDecodeError as error:
            raise HTTPException(status_code=422, detail="Invalid disease_codes JSON.") from error
        if not isinstance(decoded, list) or not all(isinstance(item, str) for item in decoded):
            raise HTTPException(status_code=422, detail="disease_codes must be a list of strings.")
        values = decoded
    return list(dict.fromkeys(value.strip() for value in values if value.strip()))


@router.post("", response_model=ReportOut, status_code=status.HTTP_201_CREATED)
async def upload_report(
    file: UploadFile = File(...),
    disease_code: str | None = Form(default=None),
    disease_codes: list[str] | None = Form(default=None),
    patient_sex: str | None = Form(default=None),
    db: Session = Depends(get_db),
):
    selected_codes = normalize_disease_codes(disease_codes, disease_code)
    unknown_codes = [
        code for code in selected_codes
        if get_seed_disease(db, code) is None
    ]
    if unknown_codes:
        raise HTTPException(status_code=422, detail="Unknown disease selection.")
    normalized_sex = patient_sex.strip().casefold() if patient_sex else None
    if normalized_sex and normalized_sex not in {"male", "female"}:
        raise HTTPException(status_code=422, detail="patient_sex must be 'male' or 'female'.")
    data, suffix = await read_validated_upload(file)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored_name = private_filename(suffix)
    (UPLOAD_DIR / stored_name).write_bytes(data)
    report = Report(
        original_filename=(file.filename or "upload")[:255],
        stored_filename=stored_name,
        disease_code=selected_codes[0] if selected_codes else None,
        disease_codes=selected_codes or None,
        patient_sex=normalized_sex,
    )
    db.add(report)
    db.commit()
    return get_report(db, report.id)


@router.get("", response_model=list[ReportOut])
def list_reports(db: Session = Depends(get_db)):
    return db.query(Report).order_by(Report.created_at.desc()).all()


@router.get("/{report_id}", response_model=ReportOut)
def report_detail(report_id: int, db: Session = Depends(get_db)):
    return get_report(db, report_id)


@router.post("/{report_id}/ocr", response_model=ReportOut)
def run_ocr(report_id: int, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    return process_report(db, report)


@router.post("/{report_id}/tests", response_model=ReportTestOut, status_code=status.HTTP_201_CREATED)
def add_test(report_id: int, payload: ReportTestCreate, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    row = ReportTest(report_id=report_id, **payload.model_dump())
    normalize_report_test(db, row)
    db.add(row)
    invalidate_analysis(report)
    db.commit()
    db.refresh(row)
    return row


@router.patch("/{report_id}/tests/{test_id}", response_model=ReportTestOut)
def update_test(report_id: int, test_id: int, payload: ReportTestPatch, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    row = db.query(ReportTest).filter(ReportTest.id == test_id, ReportTest.report_id == report_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Test row not found.")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(row, key, value)
    normalize_report_test(db, row)
    invalidate_analysis(report)
    db.commit()
    db.refresh(row)
    return row


@router.put("/{report_id}/tests/{test_id}", response_model=ReportTestOut)
def replace_test(report_id: int, test_id: int, payload: ReportTestUpdate, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    row = db.query(ReportTest).filter(ReportTest.id == test_id, ReportTest.report_id == report_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Test row not found.")
    for key, value in payload.model_dump().items():
        setattr(row, key, value)
    normalize_report_test(db, row)
    invalidate_analysis(report)
    db.commit()
    db.refresh(row)
    return row


@router.delete("/{report_id}/tests/{test_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_test(report_id: int, test_id: int, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    row = db.query(ReportTest).filter(ReportTest.id == test_id, ReportTest.report_id == report_id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Test row not found.")
    db.delete(row)
    invalidate_analysis(report)
    db.commit()


@router.get("/{report_id}/file")
def file_metadata(report_id: int, db: Session = Depends(get_db)):
    report = get_report(db, report_id)
    path = UPLOAD_DIR / report.stored_filename
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Stored report file is unavailable.")
    return {"report_id": report.id, "original_filename": report.original_filename, "stored": True}
