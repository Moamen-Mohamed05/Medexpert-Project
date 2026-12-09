from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.prolog_integration.fact_syncer import sync_db_to_prolog_facts
from app.schemas.catalog import SeedTestGroupOut
from app.services.catalog_service import list_seed_catalog

router = APIRouter(prefix="/catalog", tags=["catalog"])


@router.get("", response_model=list[SeedTestGroupOut])
def get_catalog(
    query: str | None = Query(default=None, max_length=100),
    db: Session = Depends(get_db),
):
    sync_db_to_prolog_facts(db)
    return list_seed_catalog(db, query)
