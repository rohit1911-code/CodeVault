from fastapi import APIRouter
import uuid
from typing import List

router = APIRouter()

@router.get("/")
async def list_repositories():
    return [{"id": str(uuid.uuid4()), "name": "core-api", "url": "https://github.com/org/core-api"}]

@router.post("/")
async def register_repository(url: str, name: str):
    return {"id": str(uuid.uuid4()), "name": name, "url": url, "status": "registered"}

@router.get("/{repo_id}/health")
async def get_health(repo_id: str):
    return {"id": repo_id, "health_score": 85.5, "total_findings": 12, "critical_findings": 0}

@router.get("/{repo_id}/findings")
async def get_repo_findings(repo_id: str):
    return []
    
@router.get("/{repo_id}/metrics")
async def get_repo_metrics(repo_id: str):
    return []
