from collections.abc import Mapping

from app.ocr.test_mapper import TEST_MAPPING


def normalize_unit(
    test_code: str | None,
    value: float,
    unit: str | None,
    test_mapping: Mapping[str, dict] | None = None,
    unit_conversions: Mapping[tuple[str, str], tuple[str, float, float]] | None = None,
) -> dict:
    if not unit:
        return {"value": value, "unit": None, "conversion": None}

    mapping = test_mapping if test_mapping is not None else TEST_MAPPING
    item = mapping.get(test_code) if test_code else None
    if item is None:
        return {
            "value": value,
            "unit": unit,
            "conversion": None,
            "warning": "Test is not in the catalog; value was not converted.",
        }

    canonical_unit = item["canonical_unit"]
    if unit.casefold() == canonical_unit.casefold():
        return {"value": value, "unit": canonical_unit, "conversion": None}

    conversion = (unit_conversions or {}).get((test_code, unit.casefold()))
    if conversion:
        target_unit, multiplier, offset = conversion
        converted_value = round(value * multiplier + offset, 4)
        return {
            "value": converted_value,
            "unit": target_unit,
            "conversion": f"{unit} to {target_unit}",
        }

    supported_units = {
        supported.casefold()
        for supported in item.get("supported_units", [])
    }
    if unit.casefold() in supported_units:
        return {"value": value, "unit": unit, "conversion": None}

    return {
        "value": value,
        "unit": unit,
        "conversion": None,
        "warning": "Unit is not listed as supported; value was not converted.",
    }
