from uuid import uuid4

from core.config import settings


class MoomooClient:
    """Thin stub for OpenD integration. Replace internals with futu-api wiring."""

    def __init__(self):
        self.host = settings.moomoo_host
        self.port = settings.moomoo_port
        self.trd_env = settings.moomoo_trd_env
        self.acc_id = settings.moomoo_acc_id

    def get_accounts(self) -> list[dict]:
        return [{"acc_id": self.acc_id or "SIM-ACCOUNT", "trd_env": self.trd_env}]

    def place_order(self, symbol: str, side: str, quantity: float, order_type: str) -> dict:
        return {
            "broker_order_id": f"sim-{uuid4()}",
            "status": "SUBMITTED",
            "symbol": symbol,
            "side": side,
            "quantity": quantity,
            "order_type": order_type,
        }
