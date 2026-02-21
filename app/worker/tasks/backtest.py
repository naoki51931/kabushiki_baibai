from celery_app import celery_app


@celery_app.task(name="tasks.backtest.run")
def run_backtest(strategy_id: int, symbol: str, candles: list[dict]) -> dict:
    # Minimal deterministic stub.
    return {
        "strategy_id": strategy_id,
        "symbol": symbol,
        "candles": len(candles),
        "net_pnl": 0.0,
    }
