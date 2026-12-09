import re
from collections.abc import Mapping

from rapidfuzz import fuzz, process

from app.database.catalog_seed import parse_seed_catalog


_, _seed_mapping, _, _ = parse_seed_catalog()
TEST_MAPPING = {
    code: {
        "name": item["name"],
        "canonical_unit": item["canonical_unit"],
        "supported_units": [item["canonical_unit"]],
        "aliases": list(item["aliases"]),
    }
    for code, item in _seed_mapping.items()
}


def _normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().casefold())


def map_test_name(
    name: str,
    test_mapping: Mapping[str, dict] | None = None,
) -> dict:
    mapping = test_mapping if test_mapping is not None else TEST_MAPPING
    alias_codes: dict[str, set[str]] = {}
    for code, item in mapping.items():
        aliases = [code.replace("_", " "), item["name"], *item.get("aliases", [])]
        for alias in aliases:
            normalized_alias = _normalize(alias)
            if normalized_alias:
                alias_codes.setdefault(normalized_alias, set()).add(code)

    normalized = _normalize(name)
    exact_codes = alias_codes.get(normalized, set())
    if len(exact_codes) == 1:
        code = next(iter(exact_codes))
        return {
            "test_code": code,
            "canonical_name": mapping[code]["name"],
            "suggestions": [],
        }

    candidates: dict[str, int] = {}
    matches = process.extract(
        normalized,
        list(alias_codes),
        scorer=fuzz.WRatio,
        limit=15,
        score_cutoff=65,
    )
    for alias, score, _ in matches:
        for code in alias_codes[alias]:
            candidates[code] = max(score, candidates.get(code, 0))
    suggestions = [
        {
            "test_code": code,
            "canonical_name": mapping[code]["name"],
            "score": round(score / 100, 2),
        }
        for code, score in sorted(
            candidates.items(),
            key=lambda item: (-item[1], mapping[item[0]]["name"].casefold()),
        )[:3]
    ]
    return {"test_code": None, "canonical_name": name.strip(), "suggestions": suggestions}
