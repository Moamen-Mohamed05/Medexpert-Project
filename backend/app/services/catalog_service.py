from sqlalchemy.orm import Session

from app.models import Disease, DiseaseTest, MedicalTest, SeedFinding, TestAlias, UnitConversion


def list_seed_catalog(db: Session, query: str | None = None) -> list[dict]:
    search = query.strip().casefold() if query else ""
    groups: dict[str, dict] = {}
    rows = db.query(SeedFinding).order_by(SeedFinding.test_name, SeedFinding.test_code, SeedFinding.code).all()
    for row in rows:
        test_matches = not search or search in f"{row.test_code} {row.test_name}".casefold()
        group = groups.setdefault(
            row.test_code,
            {
                "test_code": row.test_code,
                "test_name": row.test_name,
                "unit": row.unit,
                "findings": [],
            },
        )
        finding = {
            "code": row.code,
            "name": row.code.replace("_", " ").title(),
            "direction": row.direction,
            "low": row.low,
            "high": row.high,
            "sex": row.sex,
        }
        if test_matches or not search or search in " ".join(
            (row.code, row.direction, row.sex or "")
        ).casefold():
            group["findings"].append(finding)

    return [group for group in groups.values() if group["findings"]]


def list_seed_diseases(db: Session, query: str | None = None) -> list[dict]:
    grouped: dict[str, dict] = {}
    rows = (
        db.query(Disease, DiseaseTest.test_code)
        .join(DiseaseTest, DiseaseTest.disease_code == Disease.code)
        .filter(Disease.active.is_(True))
        .order_by(Disease.name, DiseaseTest.test_code)
        .all()
    )
    for disease, test_code in rows:
        option = grouped.setdefault(
            disease.code,
            {
                "code": disease.code,
                "name": disease.name,
                "description": disease.description,
                "required_test_codes": [],
            },
        )
        option["required_test_codes"].append(test_code)

    diseases = list(grouped.values())
    search = query.strip().casefold() if query else ""
    if not search:
        return diseases
    return [
        disease
        for disease in diseases
        if search
        in " ".join(
            (
                disease["code"],
                disease["name"],
                disease["description"],
                *disease["required_test_codes"],
            )
        ).casefold()
    ]


def get_seed_disease(db: Session, code: str) -> dict | None:
    disease = (
        db.query(Disease)
        .filter(Disease.code == code, Disease.active.is_(True))
        .first()
    )
    if disease is None:
        return None
    test_codes = [
        row[0]
        for row in db.query(DiseaseTest.test_code)
        .filter(DiseaseTest.disease_code == code)
        .order_by(DiseaseTest.test_code)
        .all()
    ]
    return {
        "code": disease.code,
        "name": disease.name,
        "description": disease.description,
        "required_test_codes": test_codes,
    }


def get_ocr_catalog(db: Session) -> tuple[dict[str, dict], dict[tuple[str, str], tuple[str, float, float]]]:
    tests = db.query(MedicalTest).order_by(MedicalTest.code).all()
    mapping = {
        test.code: {
            "name": test.name,
            "canonical_unit": test.canonical_unit,
            "supported_units": [test.canonical_unit],
            "aliases": [test.code.replace("_", " "), test.name],
        }
        for test in tests
    }
    for row in db.query(TestAlias).order_by(TestAlias.test_code, TestAlias.alias).all():
        if row.test_code not in mapping:
            raise ValueError(f"Alias references an unknown test: {row.test_code}")
        mapping[row.test_code]["aliases"].extend((row.alias, row.alias.replace("_", " ")))

    conversions: dict[tuple[str, str], tuple[str, float, float]] = {}
    for row in (
        db.query(UnitConversion)
        .order_by(UnitConversion.test_code, UnitConversion.from_unit)
        .all()
    ):
        if row.test_code not in mapping:
            raise ValueError(f"Unit conversion references an unknown test: {row.test_code}")
        mapping[row.test_code]["supported_units"].append(row.from_unit)
        mapping[row.test_code]["supported_units"].append(row.to_unit)
        conversions[(row.test_code, row.from_unit.casefold())] = (
            row.to_unit,
            row.multiplier,
            row.offset,
        )

    for item in mapping.values():
        canonical_unit = item["canonical_unit"]
        item["supported_units"] = [
            canonical_unit,
            *sorted(set(item["supported_units"]) - {canonical_unit}),
        ]
        item["aliases"] = sorted(set(item["aliases"]), key=str.casefold)
    return mapping, conversions


def list_medical_tests(db: Session) -> list[dict]:
    mapping, _ = get_ocr_catalog(db)
    return [
        {
            "test_code": code,
            "name": item["name"],
            "supported_units": item["supported_units"],
        }
        for code, item in mapping.items()
    ]