import re
from dataclasses import asdict, dataclass
from functools import lru_cache

from sqlalchemy.orm import Session

from app.database.seed_db import PROLOG_SOURCE


_DISEASE_FACT = re.compile(
    r"^\s*disease\((?P<code>[a-z][a-z0-9_]*),\s*"
    r"(?P<test_code>[a-z][a-z0-9_]*),\s*"
    r"(?P<low>-?(?:\d+(?:\.\d*)?|\.\d+)),\s*"
    r"(?P<high>-?(?:\d+(?:\.\d*)?|\.\d+))"
    r"(?:,\s*(?P<sex>male|female))?\)\.\s*$"
)
_DIRECTION_FACT = re.compile(r"^\s*disease_direction\(([a-z][a-z0-9_]*),\s*(low|high)\)\.")
_ALIAS_FACT = re.compile(r"^\s*test_alias\(([a-z][a-z0-9_]*),\s*([a-z][a-z0-9_]*)\)\.")
_UNIT_CONVERSION_FACT = re.compile(
    r"^\s*unit_conversion\(\s*'(?P<test_code>[a-z][a-z0-9_]*)',\s*"
    r"'(?P<from_unit>[^']+)',\s*'(?P<to_unit>[^']+)',\s*"
    r"(?P<multiplier>-?(?:\d+(?:\.\d*)?|\.\d+)),\s*"
    r"(?P<offset>-?(?:\d+(?:\.\d*)?|\.\d+))\)\."
)
_SECTION_NAME = re.compile(r"^%\s*\d+\.\s*(.+?)\s*$")
_TEST_HEADER = re.compile(r"^%\s*Test ID:\s*([a-z][a-z0-9_]*)\s*\|\s*Unit:\s*(.*?)\s*$")


@dataclass(frozen=True)
class SeedFindingData:
    seed_key: str
    code: str
    source_test_code: str
    test_code: str
    test_name: str
    unit: str
    low: float
    high: float
    sex: str | None
    direction: str


@dataclass(frozen=True)
class SeedUnitConversionData:
    test_code: str
    from_unit: str
    to_unit: str
    multiplier: float
    offset: float


@lru_cache(maxsize=1)
def parse_seed_catalog() -> tuple[
    list[SeedFindingData],
    dict[str, dict[str, object]],
    list[tuple[str, str]],
    list[SeedUnitConversionData],
]:
    headers: dict[str, tuple[str, str]] = {}
    section_name = ""
    for line in PROLOG_SOURCE.splitlines():
        section_match = _SECTION_NAME.match(line)
        if section_match:
            section_name = section_match.group(1)
        header_match = _TEST_HEADER.match(line)
        if header_match:
            headers[header_match.group(1)] = (section_name, header_match.group(2).strip())

    aliases = {
        match.group(1): match.group(2)
        for line in PROLOG_SOURCE.splitlines()
        if (match := _ALIAS_FACT.match(line))
    }

    def canonical_test_code(test_code: str) -> str:
        visited: set[str] = set()
        while test_code in aliases:
            if test_code in visited:
                raise ValueError(f"Cyclic test alias in seed data: {test_code}")
            visited.add(test_code)
            test_code = aliases[test_code]
        return test_code

    directions = {
        match.group(1): match.group(2)
        for line in PROLOG_SOURCE.splitlines()
        if (match := _DIRECTION_FACT.match(line))
    }
    test_mapping: dict[str, dict[str, object]] = {}
    for source_code, (source_name, source_unit) in headers.items():
        test_code = canonical_test_code(source_code)
        name, unit = headers.get(test_code, (source_name, source_unit))
        entry = test_mapping.setdefault(
            test_code,
            {
                "name": name,
                "canonical_unit": unit,
                "supported_units": [unit] if unit else [],
                "aliases": [],
            },
        )
        entry["aliases"].extend((source_code.replace("_", " "), source_name))

    for source_code in aliases:
        test_code = canonical_test_code(source_code)
        if test_code not in test_mapping:
            raise ValueError(f"Test alias target has no seed metadata: {test_code}")
        test_mapping[test_code]["aliases"].append(source_code.replace("_", " "))

    alias_rows = sorted(
        {
            (test_code, str(alias))
            for test_code, item in test_mapping.items()
            for alias in item["aliases"]
        }
    )
    conversions: list[SeedUnitConversionData] = []
    for line in PROLOG_SOURCE.splitlines():
        match = _UNIT_CONVERSION_FACT.match(line)
        if not match:
            continue
        test_code = canonical_test_code(match.group("test_code"))
        if test_code not in test_mapping:
            raise ValueError(f"Unit conversion references an unknown test: {test_code}")
        conversions.append(
            SeedUnitConversionData(
                test_code=test_code,
                from_unit=match.group("from_unit"),
                to_unit=match.group("to_unit"),
                multiplier=float(match.group("multiplier")),
                offset=float(match.group("offset")),
            )
        )

    findings: list[SeedFindingData] = []
    for line in PROLOG_SOURCE.splitlines():
        match = _DISEASE_FACT.match(line)
        if not match:
            continue
        code = match.group("code")
        source_test_code = match.group("test_code")
        test_code = canonical_test_code(source_test_code)
        if test_code not in test_mapping:
            raise ValueError(f"Seed finding references an unknown test: {source_test_code}")
        if code not in directions:
            raise ValueError(f"Seed finding has no direction: {code}")
        test = test_mapping[test_code]
        low = float(match.group("low"))
        high = float(match.group("high"))
        sex = match.group("sex")
        seed_key = f"{code}|{source_test_code}|{match.group('low')}|{match.group('high')}|{sex or ''}"
        findings.append(
            SeedFindingData(
                seed_key=seed_key,
                code=code,
                source_test_code=source_test_code,
                test_code=test_code,
                test_name=str(test["name"]),
                unit=str(test["canonical_unit"]),
                low=low,
                high=high,
                sex=sex,
                direction=directions[code],
            )
        )

    if not findings or not test_mapping:
        raise ValueError("The Prolog seed catalog did not contain any findings or tests.")
    for entry in test_mapping.values():
        entry["aliases"] = sorted(set(entry["aliases"]))
    return findings, test_mapping, alias_rows, conversions


def seed_catalog(db: Session) -> None:
    from app.models import (
        Disease,
        DiseaseTest,
        MedicalTest,
        SeedFinding,
        TestAlias,
        UnitConversion,
    )

    findings, test_mapping, aliases, conversions = parse_seed_catalog()
    db.query(DiseaseTest).delete(synchronize_session=False)
    db.query(TestAlias).delete(synchronize_session=False)
    db.query(UnitConversion).delete(synchronize_session=False)
    db.query(SeedFinding).delete(synchronize_session=False)
    db.query(Disease).delete(synchronize_session=False)
    db.query(MedicalTest).delete(synchronize_session=False)
    db.expunge_all()

    db.add_all(
        MedicalTest(
            code=code,
            name=str(item["name"]),
            canonical_unit=str(item["canonical_unit"]),
        )
        for code, item in test_mapping.items()
    )
    db.add_all(SeedFinding(**asdict(finding)) for finding in findings)
    db.flush()

    diseases: dict[str, list[SeedFindingData]] = {}
    for finding in findings:
        diseases.setdefault(finding.code, []).append(finding)

    disease_rows = []
    disease_test_rows = []
    for code, disease_findings in diseases.items():
        first = disease_findings[0]
        if code.startswith("low_"):
            name = f"Low {first.test_name}"
        elif code.startswith("high_"):
            name = f"High {first.test_name}"
        else:
            name = code.replace("_", " ").title()
        ranges = sorted(
            {
                (finding.sex, finding.low, finding.high, finding.unit)
                for finding in disease_findings
            },
            key=lambda item: item[0] or "",
        )
        range_text = "; ".join(
            f"{sex.title() + ': ' if sex else ''}{low:g}-{high:g} {unit}"
            for sex, low, high, unit in ranges
        )
        description = (
            f"{first.test_name}; {first.direction} seed finding. "
            f"Seed range(s): {range_text}. Reference data only, not a diagnosis."
        )
        disease_rows.append(
            Disease(code=code, name=name, description=description, active=True)
        )
        disease_test_rows.extend(
            DiseaseTest(disease_code=code, test_code=test_code)
            for test_code in sorted({finding.test_code for finding in disease_findings})
        )

    db.add_all(disease_rows)
    db.add_all(disease_test_rows)
    db.add_all(TestAlias(test_code=code, alias=alias) for code, alias in aliases)
    db.add_all(UnitConversion(**asdict(conversion)) for conversion in conversions)
    db.commit()
