from datetime import datetime

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, ValidationInfo, field_validator


class ReportTestOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    test_name: str
    test_code: str | None
    value: float | None
    normalized_value: float | None = None
    unit: str | None
    normalized_unit: str | None = None
    reference_range: str | None
    confidence: float | None
    verified: bool
    source_text: str | None
    unit_conversion: str | None = None
    suggestions: list[dict] = Field(default_factory=list)
    unit_warning: str | None = None


class ReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    original_filename: str
    disease_code: str | None
    disease_codes: list[str] = Field(default_factory=list)
    patient_sex: str | None = None
    status: str
    created_at: datetime
    tests: list[ReportTestOut] = Field(default_factory=list)

    @field_validator("disease_codes", mode="before")
    @classmethod
    def preserve_legacy_disease_code(
        cls,
        value: list[str] | None,
        info: ValidationInfo,
    ) -> list[str]:
        if value:
            return value
        legacy_code = info.data.get("disease_code")
        return [legacy_code] if legacy_code else []


class ReportTestUpdate(BaseModel):
    test_name: str = Field(
        min_length=1,
        max_length=160,
        validation_alias=AliasChoices("test_name", "raw_name"),
    )
    test_code: str | None = Field(default=None, max_length=80)
    value: float | None = None
    unit: str | None = Field(default=None, max_length=40)
    reference_range: str | None = Field(default=None, max_length=100)
    verified: bool


class ReportTestCreate(ReportTestUpdate):
    verified: bool = True
    confidence: float | None = Field(default=None, ge=0, le=1)
    source_text: str | None = None


class ReportTestPatch(BaseModel):
    test_name: str | None = Field(default=None, min_length=1, max_length=160)
    test_code: str | None = Field(default=None, max_length=80)
    value: float | None = None
    unit: str | None = Field(default=None, max_length=40)
    reference_range: str | None = Field(default=None, max_length=100)
    verified: bool | None = None
