import re
from collections.abc import Mapping

from app.ocr.test_mapper import map_test_name
from app.ocr.unit_converter import normalize_unit

ROW_PATTERN = re.compile(
    r"^\s*(?P<name>[A-Za-z][A-Za-z0-9 %()/.-]*?)\s+"
    r"(?P<value>-?\d+(?:[.,]\d+)?)\s*"
    r"(?P<unit>[A-Za-zµμ][A-Za-z0-9µμ/%^.-]*|%)?"
    r"(?:\s+(?P<reference>(?:<|>|≤|≥)?\s*\d+(?:[.,]\d+)?\s*(?:-|–|to)\s*(?:<|>|≤|≥)?\s*\d+(?:[.,]\d+)?))?\s*$",
    re.IGNORECASE,
)


def parse_lab_rows(
    lines: list[dict],
    test_mapping: Mapping[str, dict] | None = None,
    unit_conversions: Mapping[tuple[str, str], tuple[str, float, float]] | None = None,
) -> list[dict]:
    rows = []
    for line in lines:
        text = str(line.get("text", "")).strip()
        match = ROW_PATTERN.match(text)
        if not match:
            continue
        values = match.groupdict()
        mapping = map_test_name(values["name"], test_mapping)
        value = float(values["value"].replace(",", "."))
        normalized = normalize_unit(
            mapping["test_code"],
            value,
            values.get("unit"),
            test_mapping,
            unit_conversions,
        )
        rows.append({
            "test_name": mapping["canonical_name"],
            "test_code": mapping["test_code"],
            "value": normalized["value"],
            "unit": normalized["unit"],
            "raw_value": value,
            "raw_unit": values.get("unit"),
            "reference_range": values.get("reference"),
            "confidence": max(0.0, min(1.0, float(line.get("confidence", 1.0)))),
            "verified": False,
            "source_text": text,
            "unit_conversion": normalized.get("conversion"),
            "suggestions": mapping["suggestions"],
            "unit_warning": normalized.get("warning"),
        })
    return rows
