from pydantic import BaseModel


class DiseaseOption(BaseModel):
    code: str
    name: str
    description: str
    required_test_codes: list[str]
