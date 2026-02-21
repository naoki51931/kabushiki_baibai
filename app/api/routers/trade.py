from uuid import uuid4

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.db import get_db
from models.order import Order
from models.position import Position
from schemas.trade import PlaceOrderRequest
from services.moomoo_client import MoomooClient
from services.risk_guard import validate_order

router = APIRouter(prefix="/trade", tags=["trade"])


def serialize_order(order: Order) -> dict:
    return {
        "id": order.id,
        "strategy_id": order.strategy_id,
        "broker_order_id": order.broker_order_id,
        "symbol": order.symbol,
        "side": order.side,
        "quantity": order.quantity,
        "order_type": order.order_type,
        "status": order.status,
        "idempotency_key": order.idempotency_key,
        "created_at": order.created_at.isoformat() if order.created_at else None,
    }


def serialize_position(position: Position) -> dict:
    return {
        "id": position.id,
        "symbol": position.symbol,
        "quantity": position.quantity,
        "avg_price": position.avg_price,
        "updated_at": position.updated_at.isoformat() if position.updated_at else None,
    }


@router.get("/accounts")
def get_accounts():
    client = MoomooClient()
    return client.get_accounts()


@router.post("/orders")
def place_order(payload: PlaceOrderRequest, db: Session = Depends(get_db)):
    validate_order(payload.quantity)
    key = f"{payload.strategy_id}:{payload.symbol}:{payload.side}:{uuid4()}"

    order = Order(
        strategy_id=payload.strategy_id,
        symbol=payload.symbol,
        side=payload.side,
        quantity=payload.quantity,
        order_type=payload.order_type,
        idempotency_key=key,
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    result = MoomooClient().place_order(payload.symbol, payload.side, payload.quantity, payload.order_type)
    order.broker_order_id = result["broker_order_id"]
    order.status = result["status"]
    db.commit()

    pos = db.query(Position).filter(Position.symbol == payload.symbol).first()
    signed_qty = payload.quantity if payload.side.upper() == "BUY" else -payload.quantity
    if not pos:
        pos = Position(symbol=payload.symbol, quantity=0, avg_price=0)
        db.add(pos)
    pos.quantity += signed_qty
    db.commit()

    return {"id": order.id, "broker_order_id": order.broker_order_id, "status": order.status}


@router.get("/orders")
def list_orders(db: Session = Depends(get_db)):
    rows = db.query(Order).order_by(Order.id.desc()).limit(200).all()
    return [serialize_order(r) for r in rows]


@router.get("/positions")
def list_positions(db: Session = Depends(get_db)):
    rows = db.query(Position).all()
    return [serialize_position(r) for r in rows]
