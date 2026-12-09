import math
import os
import tempfile
from pathlib import Path

from sqlalchemy.orm import Session

from app.core.config import BACKEND_DIR
from app.models import Disease, DiseaseTest, MedicalTest, SeedFinding, TestAlias, UnitConversion


FACTS_PATH = BACKEND_DIR / "db_synced_facts.pl"


def _atom(value: str) -> str:
    escaped = []
    for character in value:
        if character == "\\":
            escaped.append("\\\\")
        elif character == "'":
            escaped.append("''")
        elif character == "\n":
            escaped.append("\\n")
        elif character == "\r":
            escaped.append("\\r")
        elif character == "\t":
            escaped.append("\\t")
        elif ord(character) < 32:
            escaped.append(f"\\x{ord(character):x}\\")
        else:
            escaped.append(character)
    return "'" + "".join(escaped) + "'"


def _number(value: float | None) -> str:
    if value is None:
        return "none"
    if not math.isfinite(value):
        raise ValueError(f"Cannot write non-finite Prolog numeric value: {value}")
    return format(value, ".15g")


def _bound(value: float | None) -> str:
    return "none" if value is None else _number(value)


def sync_db_to_prolog_facts(db: Session) -> Path:
    diseases = db.query(Disease).order_by(Disease.code).all()
    tests = db.query(MedicalTest).order_by(MedicalTest.code).all()
    mappings = (
        db.query(DiseaseTest)
        .order_by(DiseaseTest.disease_code, DiseaseTest.test_code)
        .all()
    )
    findings = (
        db.query(SeedFinding)
        .order_by(SeedFinding.test_code, SeedFinding.sex, SeedFinding.low, SeedFinding.high)
        .all()
    )
    aliases = (
        db.query(TestAlias)
        .order_by(TestAlias.test_code, TestAlias.alias)
        .all()
    )
    conversions = (
        db.query(UnitConversion)
        .order_by(UnitConversion.test_code, UnitConversion.from_unit, UnitConversion.to_unit)
        .all()
    )

    ranges_by_test: dict[str, list[SeedFinding]] = {}
    for finding in findings:
        ranges_by_test.setdefault(finding.test_code, []).append(finding)

    lines = ["% Generated from live MedExpert catalog tables; do not edit manually."]
    for disease in diseases:
        lines.append(f"db_disease({_atom(disease.code)}, {_atom(disease.name)}).")

    directions = sorted({(finding.code, finding.direction) for finding in findings})
    for disease_code, direction in directions:
        lines.append(
            f"db_disease_direction({_atom(disease_code)}, {_atom(direction)})."
        )

    for test in tests:
        ranges = ranges_by_test.get(test.code, [])
        ref_min = min((row.low for row in ranges), default=None)
        ref_max = max((row.high for row in ranges), default=None)
        lines.append(
            "db_test("
            f"{_atom(test.code)}, {_atom(test.name)}, {_atom(test.canonical_unit)}, "
            f"{_bound(ref_min)}, {_bound(ref_max)})."
        )

    for mapping in mappings:
        required = getattr(mapping, "is_required", True)
        required_atom = "true" if required else "false"
        lines.append(
            f"db_disease_test({_atom(mapping.disease_code)}, "
            f"{_atom(mapping.test_code)}, {required_atom})."
        )

    for test_code, ranges in sorted(ranges_by_test.items()):
        distinct_ranges = {
            (row.low, row.high, row.sex)
            for row in ranges
        }
        for low, high, sex in sorted(
            distinct_ranges,
            key=lambda item: (item[2] or "", item[0], item[1]),
        ):
            sex_term = _atom(sex) if sex else "none"
            lines.append(
                f"db_reference_range({_atom(test_code)}, {_number(low)}, "
                f"{_number(high)}, {sex_term})."
            )

    for alias in aliases:
        lines.append(f"db_test_alias({_atom(alias.test_code)}, {_atom(alias.alias)}).")

    for conversion in conversions:
        lines.append(
            "db_unit_conversion("
            f"{_atom(conversion.test_code)}, {_atom(conversion.from_unit)}, "
            f"{_atom(conversion.to_unit)}, {_number(conversion.multiplier)}, "
            f"{_number(conversion.offset)})."
        )

    output_path = Path(FACTS_PATH)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(lines) + "\n"
    if output_path.is_file() and output_path.read_text(encoding="utf-8") == content:
        return output_path

    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=output_path.parent,
            prefix=f"{output_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(content)
        os.replace(temporary_path, output_path)
    except OSError:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise
    return output_path
