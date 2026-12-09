from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import AnalysisResult
from app.prolog_integration.fact_syncer import sync_db_to_prolog_facts
from app.prolog_integration.prolog_runner import (
    PrologEngineError,
    ScreeningRequest,
    run_screening,
)
from app.services.catalog_service import get_seed_disease
from app.services.report_service import get_report


def analyze_report(
    db: Session,
    report_id: int,
    disease_code: str | None = None,
    age: int | None = None,
    sex: str | None = None,
    disease_codes: list[str] | None = None,
    patient_sex: str | None = None,
) -> AnalysisResult:
    report = get_report(db, report_id)
    persisted_codes = list(dict.fromkeys(report.disease_codes or []))
    requested_codes = list(dict.fromkeys(code.strip() for code in disease_codes or [] if code.strip()))
    if len(persisted_codes) > 1:
        selected_codes = persisted_codes
    elif requested_codes:
        selected_codes = requested_codes
    elif disease_code:
        selected_codes = [disease_code.strip()]
    elif persisted_codes:
        selected_codes = persisted_codes
    elif report.disease_code:
        selected_codes = [report.disease_code]
    else:
        raise HTTPException(status_code=422, detail="Select at least one disease before analysis.")

    diseases = []
    for selected_code in selected_codes:
        disease = get_seed_disease(db, selected_code)
        if disease is None:
            raise HTTPException(status_code=404, detail="Unknown disease selection.")
        diseases.append(disease)

    normalized_sex = (
        report.patient_sex
        or patient_sex
        or sex
    )
    normalized_sex = normalized_sex.strip().casefold() if normalized_sex else None
    if normalized_sex and normalized_sex not in {"male", "female"}:
        raise HTTPException(status_code=422, detail="patient_sex must be 'male' or 'female'.")

    verified = [
        row
        for row in report.tests
        if row.verified and row.test_code is not None
    ]
    if not verified:
        raise HTTPException(status_code=409, detail="Verify at least one extracted test row before analysis.")
    verified_rows = [
        {
            "test_code": row.test_code,
            "value": (
                row.normalized_value
                if row.normalized_value is not None
                else row.value
            ),
            "unit": row.normalized_unit or row.unit,
            "verified": True,
        }
        for row in verified
    ]
    sync_db_to_prolog_facts(db)
    try:
        disease_results = [
            run_screening(
                ScreeningRequest(
                    disease_code=disease["code"],
                    required_test_codes=disease["required_test_codes"],
                    verified_rows=verified_rows,
                    age=age,
                    sex=normalized_sex,
                )
            )
            for disease in diseases
        ]
    except PrologEngineError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    for disease, disease_result in zip(diseases, disease_results):
        disease_result["disease_name"] = disease["name"]
    result = dict(disease_results[0])
    result["disease_results"] = disease_results
    result["screened_count"] = len(disease_results)
    result["patient_sex"] = normalized_sex
    saved = report.analysis or AnalysisResult(report_id=report.id)
    saved.engine_label = result["engine_label"]
    saved.result = result
    db.add(saved)
    report.disease_code = selected_codes[0]
    report.disease_codes = selected_codes
    report.patient_sex = normalized_sex
    report.status = "analyzed_mock" if result["engine_mode"] == "mock" else "analyzed_prolog"
    db.commit()
    db.refresh(saved)
    return saved
