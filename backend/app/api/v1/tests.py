from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.ocr.test_mapper import map_test_name
from app.services.catalog_service import get_ocr_catalog, list_medical_tests

router = APIRouter(prefix="/tests", tags=["tests"])


@router.get("")
def list_tests(db: Session = Depends(get_db)):
    return list_medical_tests(db)


@router.get("/suggest")
def suggest_test_name(
    q: str = Query(min_length=1, max_length=160),
    db: Session = Depends(get_db),
):
    test_mapping, _ = get_ocr_catalog(db)
    return map_test_name(q, test_mapping)
