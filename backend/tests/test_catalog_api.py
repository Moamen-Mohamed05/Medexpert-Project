from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.database.base import Base
from app.database.catalog_seed import parse_seed_catalog, seed_catalog
from app.models import (
    Disease,
    DiseaseTest,
    MedicalTest,
    SeedFinding,
    TestAlias,
    UnitConversion,
)
from app.ocr.parser import parse_lab_rows
from app.services.catalog_service import (
    get_ocr_catalog,
    list_medical_tests,
    list_seed_catalog,
    list_seed_diseases,
)


def test_seed_findings_are_loaded_and_searchable_in_database():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    try:
        with Session(engine) as db:
            seed_catalog(db)
            catalog = list_seed_catalog(db)

            assert db.query(Disease).count() == 864
            assert db.query(MedicalTest).count() == 478
            assert db.query(DiseaseTest).count() == 864
            assert db.query(TestAlias).count() > 0
            assert db.query(UnitConversion).count() == 1
            conversion = db.query(UnitConversion).one()
            assert (
                conversion.test_code,
                conversion.from_unit,
                conversion.to_unit,
                conversion.multiplier,
                conversion.offset,
            ) == ("fasting_glucose", "mmol/L", "mg/dL", 18.0182, 0)
            assert db.query(SeedFinding).count() == 936
            assert len(catalog) == 478
            glucose = next(group for group in catalog if group["test_code"] == "fasting_glucose")
            assert {finding["code"] for finding in glucose["findings"]} >= {
                "hypoglycemia_alert",
                "elevated_fasting_glucose",
            }
            assert len(list_seed_catalog(db, "absolute basophil count")) == 1

            diseases = list_seed_diseases(db)
            assert len(diseases) == 864
            assert not any(disease["code"] == "diabetes_screening" for disease in diseases)
            basophil = next(
                disease for disease in diseases
                if disease["code"] == "low_absolute_basophil_count"
            )
            assert basophil["required_test_codes"] == ["absolute_basophil_count"]
            assert len(list_seed_diseases(db, "low_absolute_basophil_count")) == 1
            assert list_medical_tests(db)[0]["test_code"]
            mapping, conversions = get_ocr_catalog(db)
            assert mapping["absolute_basophil_count"]["name"] == "Absolute Basophil Count"
            assert conversions == {
                ("fasting_glucose", "mmol/l"): ("mg/dL", 18.0182, 0)
            }

            seed_catalog(db)
            assert db.query(SeedFinding).count() == 936
            assert db.query(Disease).count() == 864
            assert db.query(MedicalTest).count() == 478
    finally:
        engine.dispose()


def test_ocr_maps_test_names_from_seed_catalog():
    findings, test_mapping, aliases, conversions = parse_seed_catalog()
    assert len(findings) == 936
    assert len(test_mapping) == 478
    assert aliases
    assert len(conversions) == 1
    assert conversions[0].test_code == "fasting_glucose"

    extracted = parse_lab_rows(
        [{"text": "Absolute Basophil Count 150 cells/uL 0 - 200", "confidence": 0.99}]
    )

    assert len(extracted) == 1
    assert extracted[0]["test_code"] == "absolute_basophil_count"
    assert extracted[0]["value"] == 150