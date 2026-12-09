from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.disease import DiseaseOption
from app.services.catalog_service import list_seed_diseases

router = APIRouter(prefix="/diseases", tags=["diseases"])


@router.get("", response_model=list[DiseaseOption])
def list_diseases(
    query: str | None = Query(default=None, max_length=100),
    db: Session = Depends(get_db),
):
    return list_seed_diseases(db, query)
