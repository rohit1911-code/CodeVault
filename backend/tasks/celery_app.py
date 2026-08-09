from celery import Celery
from config import settings

celery_app = Celery(
    "codevault",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

celery_app.conf.task_routes = {
    "backend.tasks.analysis.*": "analysis-queue"
}
