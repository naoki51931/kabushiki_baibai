from celery_app import celery_app


@celery_app.task(name="tasks.signal.run_strategy_tick")
def run_strategy_tick(strategy_id: int, symbol: str) -> dict:
    # Placeholder signal engine.
    action = "BUY"
    quantity = 1
    return {
        "strategy_id": strategy_id,
        "symbol": symbol,
        "action": action,
        "quantity": quantity,
    }
