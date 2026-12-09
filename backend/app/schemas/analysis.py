from pydantic import BaseModel, Field, field_validator


class AnalysisRequest(BaseModel):
    disease_code: str | None = None
    disease_codes: list[str] | None = None
    age: int | None = Field(default=None, ge=0, le=130)
    sex: str | None = Field(default=None, max_length=12)
    patient_sex: str | None = Field(default=None, max_length=12)

    @field_validator("sex", "patient_sex")
    @classmethod
    def normalize_sex(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = value.strip().casefold()
        if normalized not in {"male", "female"}:
            raise ValueError("Sex must be either 'male' or 'female'.")
        return normalized


class AnalysisOut(BaseModel):
    report_id: int
    engine_label: str
    result: dict
