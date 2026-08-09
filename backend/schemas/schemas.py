from pydantic import BaseModel, UUID4, Field
from typing import List, Optional
from datetime import datetime

class AnalysisRequest(BaseModel):
    code: str
    language: str = "python"
    
class FindingResponse(BaseModel):
    id: Optional[str] = None
    type: str
    severity: str
    file_path: str
    line_number: int
    message: str
    code_snippet: Optional[str] = None
    remediation: Optional[str] = None

class AnalysisResponse(BaseModel):
    job_id: Optional[str] = None
    status: str
    findings: List[FindingResponse] = []
    summary: dict = {}

class RepositoryHealth(BaseModel):
    id: str
    name: str
    health_score: float
    total_findings: int
    critical_findings: int

class DeveloperProfile(BaseModel):
    id: str
    username: str
    quality_score: float

class ComplianceReport(BaseModel):
    framework: str
    passed: bool
    violations: List[dict]

class DashboardOverview(BaseModel):
    total_repositories: int
    average_health_score: float
    active_findings: int
    critical_vulnerabilities: int

class TrendData(BaseModel):
    date: str
    value: int
