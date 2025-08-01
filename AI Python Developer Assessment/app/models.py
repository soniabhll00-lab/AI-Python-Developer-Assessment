from pydantic import BaseModel
from typing import List

class Violation(BaseModel):
    sentence: str
    issue: str
    suggestion: str

class ComplianceRequest(BaseModel):
    guidelines: str

class CorrectionRequest(BaseModel):
    text: str
    guidelines: str
    violations: List[Violation]

class ComplianceReport(BaseModel):
    violations: List[Violation]
