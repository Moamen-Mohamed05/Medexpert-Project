from sqlalchemy.orm import Session

from app.prolog_integration.fact_syncer import sync_db_to_prolog_facts


def export_synced_facts(db: Session) -> None:
    sync_db_to_prolog_facts(db)
