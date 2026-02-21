from datetime import datetime, timezone

from celery_app import celery_app


@celery_app.task(name="tasks.reconcile.run")
def run_reconcile() -> dict:
    return {"status": "ok", "checked_at": datetime.now(timezone.utc).isoformat()}
