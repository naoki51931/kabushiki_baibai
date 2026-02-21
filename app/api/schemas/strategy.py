from pydantic import BaseModel


class StrategyCreate(BaseModel):
    name: str
    symbol: str
    params: dict


class StrategyResponse(BaseModel):
    id: int
    name: str
    symbol: str
    params: dict
    is_active: bool
