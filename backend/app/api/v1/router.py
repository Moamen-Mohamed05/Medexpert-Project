from fastapi import APIRouter

from app.api.v1.analysis import router as analysis_router
from app.api.v1.catalog import router as catalog_router
from app.api.v1.diseases import router as diseases_router
from app.api.v1.reports import router as reports_router
from app.api.v1.tests import router as tests_router

router = APIRouter()
router.include_router(catalog_router)
router.include_router(diseases_router)
router.include_router(tests_router)
router.include_router(reports_router)
router.include_router(analysis_router)
