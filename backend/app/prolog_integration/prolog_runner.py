import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from app.core.config import BACKEND_DIR
from app.prolog_integration import fact_syncer


MOCK_ENGINE_LABEL = "[MOCK ENGINE — AWAITING SWI-PROLOG]"
SWI_ENGINE_LABEL = "SWI-Prolog Expert Screening"
PROLOG_ENGINE_PATH = BACKEND_DIR / "prolog" / "engine.pl"
PROLOG_TIMEOUT_SECONDS = 10


@dataclass(frozen=True)
class ScreeningRequest:
    disease_code: str
    required_test_codes: list[str]
    verified_rows: list[dict]
    age: int | None = None
    sex: str | None = None


class PrologEngineError(RuntimeError):
    """Raised when the configured SWI-Prolog engine cannot complete a request."""


class MockPrologEngine:
    """Optional contract-only fallback; it does not interpret laboratory values."""

    def run(self, request: ScreeningRequest) -> dict:
        present = {
            row["test_code"]
            for row in request.verified_rows
            if row.get("test_code")
        }
        missing = [
            {"test_code": code, "test_name": code.replace("_", " ")}
            for code in request.required_test_codes
            if code not in present
        ]
        return {
            "engine_mode": "mock",
            "engine_label": MOCK_ENGINE_LABEL,
            "status": "mock_only",
            "disease_code": request.disease_code,
            "screening_status": "incomplete_data" if missing else "mock_only",
            "summary": "No medical interpretation was performed by the mock workflow.",
            "risk_level": "incomplete_data",
            "triggered_rules": [],
            "abnormal_markers": [],
            "missing_required_tests": missing,
            "missing_test_codes": [row["test_code"] for row in missing],
            "verified_row_count": len(request.verified_rows),
            "verified_rows_included": len(request.verified_rows),
            "message": "Mock screening is enabled; no laboratory interpretation was performed.",
        }


class SwiPrologEngine:
    def run(self, request: ScreeningRequest) -> dict:
        executable = _resolve_swipl()
        payload = {
            "disease_code": request.disease_code,
            "verified_rows": [
                {
                    "test_code": row.get("test_code"),
                    "value": row.get("value"),
                    "unit": row.get("unit"),
                }
                for row in request.verified_rows
                if row.get("verified", True) is True and row.get("test_code")
            ],
            "patient_context": {
                "age": request.age,
                "sex": request.sex,
            },
        }
        environment = os.environ.copy()
        environment["MEDEXPERT_FACTS_PATH"] = str(fact_syncer.FACTS_PATH)

        try:
            completed = subprocess.run(
                [executable, "-q", "-s", str(PROLOG_ENGINE_PATH)],
                input=json.dumps(payload, ensure_ascii=False),
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=BACKEND_DIR,
                env=environment,
                timeout=PROLOG_TIMEOUT_SECONDS,
                check=False,
            )
        except FileNotFoundError as error:
            raise PrologEngineError(
                "SWI-Prolog was not found. Install it or set SWIPL_PATH to swipl.exe."
            ) from error
        except subprocess.TimeoutExpired as error:
            raise PrologEngineError(
                f"SWI-Prolog exceeded the {PROLOG_TIMEOUT_SECONDS}-second timeout."
            ) from error
        except OSError as error:
            raise PrologEngineError(f"Unable to start SWI-Prolog: {error}") from error

        if completed.returncode != 0:
            detail = completed.stderr.strip() or "SWI-Prolog exited without an error message."
            raise PrologEngineError(f"SWI-Prolog failed: {detail}")
        try:
            result = json.loads(completed.stdout)
        except json.JSONDecodeError as error:
            raise PrologEngineError("SWI-Prolog returned invalid JSON.") from error
        if not isinstance(result, dict):
            raise PrologEngineError("SWI-Prolog returned a JSON value other than an object.")
        result["engine_mode"] = "swi-prolog"
        result["engine_label"] = SWI_ENGINE_LABEL
        result["verified_row_count"] = len(payload["verified_rows"])
        result["verified_rows_included"] = len(payload["verified_rows"])
        return result


def _resolve_swipl() -> str:
    configured = os.getenv("SWIPL_PATH", "swipl").strip() or "swipl"
    located = shutil.which(configured)
    if located:
        return located
    if configured != "swipl":
        located = shutil.which("swipl")
        if located:
            return located
    if configured == "swipl":
        program_files = os.getenv("ProgramFiles", r"C:\Program Files")
        common_install = Path(program_files) / "swipl" / "bin" / "swipl.exe"
        if common_install.is_file():
            return str(common_install)
    return configured


def run_screening(request: ScreeningRequest) -> dict:
    if os.getenv("USE_MOCK_PROLOG", "").strip().casefold() == "true":
        return MockPrologEngine().run(request)
    return SwiPrologEngine().run(request)
