from pydantic import BaseModel


class PlaceOrderRequest(BaseModel):
    strategy_id: int
    symbol: str
    side: str
    quantity: float
    order_type: str = "MARKET"
