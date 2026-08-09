from fastapi import APIRouter, HTTPException, BackgroundTasks
from schemas.schemas import AnalysisRequest, AnalysisResponse
from analyzer.engine import CodeAnalyzer
import uuid

router = APIRouter()
analyzer = CodeAnalyzer()

jobs = {}

@router.post("/snippet", response_model=AnalysisResponse)
async def analyze_snippet(request: AnalysisRequest):
    findings = analyzer.analyze(request.code, request.language)
    
    return AnalysisResponse(
        status="completed",
        findings=findings,
        summary={
            "total_findings": len(findings),
            "critical": len([f for f in findings if f.severity == "critical"]),
            "high": len([f for f in findings if f.severity == "high"]),
            "medium": len([f for f in findings if f.severity == "medium"]),
            "low": len([f for f in findings if f.severity == "low"])
        }
    )

@router.post("/", response_model=AnalysisResponse)
async def submit_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    jobs[job_id] = AnalysisResponse(job_id=job_id, status="pending")
    
    def run_analysis():
        findings = analyzer.analyze(request.code, request.language)
        jobs[job_id] = AnalysisResponse(
            job_id=job_id,
            status="completed",
            findings=findings,
            summary={"total": len(findings)}
        )
        
    background_tasks.add_task(run_analysis)
    return jobs[job_id]

@router.get("/{job_id}", response_model=AnalysisResponse)
async def get_analysis(job_id: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs[job_id]
