"""Celery worker:  celery -A api.worker worker --loglevel=info"""
import os

from celery import Celery

app = Celery("tariff", broker=os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0"))
app.conf.task_acks_late = True
app.conf.worker_prefetch_multiplier = 1


@app.task(name="ingest")
def ingest_task(job_id: int) -> None:
    from api.jobs import ingest
    ingest(job_id)
