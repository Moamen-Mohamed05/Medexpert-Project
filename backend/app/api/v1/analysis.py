from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.analysis import AnalysisOut, AnalysisRequest
from app.services.analysis_service import analyze_report

router = APIRouter(prefix="/reports", tags=["analysis"])


@router.post("/{report_id}/analyze", response_model=AnalysisOut, include_in_schema=False)
@router.post("/{report_id}/analysis", response_model=AnalysisOut)
def analyze(report_id: int, payload: AnalysisRequest, db: Session = Depends(get_db)):
    saved = analyze_report(
        db,
        report_id,
        payload.disease_code,
        age=payload.age,
        sex=payload.sex,
        disease_codes=payload.disease_codes,
        patient_sex=payload.patient_sex,
    )
    return AnalysisOut(report_id=report_id, engine_label=saved.engine_label, result=saved.result)


@router.get("/{report_id}/analysis", response_model=AnalysisOut)
def get_analysis(report_id: int, db: Session = Depends(get_db)):
    from fastapi import HTTPException
    from app.services.report_service import get_report

    report = get_report(db, report_id)
    if not report.analysis:
        raise HTTPException(status_code=404, detail="No analysis result is available.")
    return AnalysisOut(report_id=report_id, engine_label=report.analysis.engine_label, result=report.analysis.result)
