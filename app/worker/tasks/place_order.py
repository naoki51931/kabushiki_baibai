import os

import httpx

from celery_app import celery_app

API_URL = os.getenv("API_INTERNAL_URL", "http://api:8000")


@celery_app.task(name="tasks.place_order.submit")
def submit_order(strategy_id: int, symbol: str, side: str, quantity: float, order_type: str = "MARKET"):
    payload = {
        "strategy_id": strategy_id,
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "order_type": order_type,
    }
    with httpx.Client(timeout=10) as client:
        response = client.post(f"{API_URL}/trade/orders", json=payload)
        response.raise_for_status()
        return response.json()
