from celery import Celery

from config import settings

celery_app = Celery(
    "kabushiki_worker",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=[
        "tasks.market_data",
        "tasks.signal",
        "tasks.place_order",
        "tasks.reconcile",
        "tasks.backtest",
    ],
)

celery_app.conf.update(
    task_default_queue="trade",
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)
