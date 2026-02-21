from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.db import get_db
from models.audit import AuditLog
from models.strategy import Strategy
from schemas.strategy import StrategyCreate

router = APIRouter(prefix="/strategies", tags=["strategy"])


def serialize(strategy: Strategy) -> dict:
    return {
        "id": strategy.id,
        "user_id": strategy.user_id,
        "name": strategy.name,
        "symbol": strategy.symbol,
        "params": strategy.params,
        "is_active": strategy.is_active,
        "created_at": strategy.created_at.isoformat() if strategy.created_at else None,
    }


@router.post("")
def create_strategy(payload: StrategyCreate, db: Session = Depends(get_db)):
    strategy = Strategy(user_id=1, name=payload.name, symbol=payload.symbol, params=payload.params)
    db.add(strategy)
    db.add(AuditLog(user_id=1, action="strategy.create", payload={"name": payload.name}))
    db.commit()
    db.refresh(strategy)
    return serialize(strategy)


@router.get("")
def list_strategies(db: Session = Depends(get_db)):
    rows = db.query(Strategy).all()
    return [serialize(r) for r in rows]


@router.post("/{strategy_id}/start")
def start_strategy(strategy_id: int, db: Session = Depends(get_db)):
    strategy = db.query(Strategy).filter(Strategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="strategy not found")
    strategy.is_active = True
    db.add(AuditLog(user_id=1, action="strategy.start", payload={"strategy_id": strategy_id}))
    db.commit()
    return {"status": "started", "strategy_id": strategy_id}


@router.post("/{strategy_id}/stop")
def stop_strategy(strategy_id: int, db: Session = Depends(get_db)):
    strategy = db.query(Strategy).filter(Strategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="strategy not found")
    strategy.is_active = False
    db.add(AuditLog(user_id=1, action="strategy.stop", payload={"strategy_id": strategy_id}))
    db.commit()
    return {"status": "stopped", "strategy_id": strategy_id}
