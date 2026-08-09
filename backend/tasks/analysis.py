from tasks.celery_app import celery_app
from analyzer.engine import CodeAnalyzer
from database import SessionLocal
import logging

logger = logging.getLogger(__name__)

@celery_app.task(name="backend.tasks.analysis.analyze_code_task")
def analyze_code_task(repo_id: str, code: str, language: str = "python"):
    analyzer = CodeAnalyzer()
    findings = analyzer.analyze(code, language)
    
    db = SessionLocal()
    try:
        db.commit()
    except Exception as e:
        logger.error(f"Error saving findings: {e}")
        db.rollback()
    finally:
        db.close()
        
    return {"status": "completed", "finding_count": len(findings)}

@celery_app.task(name="backend.tasks.analysis.analyze_pull_request")
def analyze_pull_request(pr_id: str):
    pass
