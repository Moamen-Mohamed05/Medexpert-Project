from pydantic import BaseModel


class SeedFindingOut(BaseModel):
    code: str
    name: str
    direction: str
    low: float
    high: float
    sex: str | None


class SeedTestGroupOut(BaseModel):
    test_code: str
    test_name: str
    unit: str
    findings: list[SeedFindingOut]