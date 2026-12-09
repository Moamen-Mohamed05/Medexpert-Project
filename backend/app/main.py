from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import router as api_router
from app.core.config import ALLOWED_ORIGINS, API_PREFIX
from app.database.base import Base
from app.database.migrations import (
    migrate_report_patient_screening_columns,
    migrate_report_test_normalized_columns,
)
from app.database.seed_db import seed_db
from app.database.session import SessionLocal, engine
from app import models  # noqa: F401
from app.models import Disease, MedicalTest
from app.prolog_integration.fact_syncer import sync_db_to_prolog_facts

Base.metadata.create_all(bind=engine)
migrate_report_test_normalized_columns(engine)
migrate_report_patient_screening_columns(engine)
with SessionLocal() as db:
    if not db.query(Disease.code).first() and not db.query(MedicalTest.code).first():
        seed_db(db)
    sync_db_to_prolog_facts(db)
app = FastAPI(title="MedExpert Milestone 2 API", version="0.2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(api_router, prefix=API_PREFIX)


@app.get("/health")
def health():
    return {"status": "ok", "milestone": 2}
