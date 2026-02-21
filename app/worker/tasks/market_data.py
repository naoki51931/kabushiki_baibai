from celery_app import celery_app


@celery_app.task(name="tasks.market_data.ingest")
def ingest_market_data(symbol: str) -> dict:
    return {"symbol": symbol, "status": "ingested"}
