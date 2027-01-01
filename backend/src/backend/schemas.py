from typing import Literal

from pydantic import BaseModel, Field


class AuditRequest(BaseModel):
    code: str = Field(min_length=1, max_length=15000)
    language: str = "python"

class Finding(BaseModel):
    severity: Literal["high", "medium", "low", "info"]
    title: str
    line: int | None = None
    description: str
    recommendation: str

class AuditResponse(BaseModel):
    summary: str
    findings: list[Finding]

class AuditError(Exception):
    pass