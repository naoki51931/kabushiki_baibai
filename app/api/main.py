from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from core.db import Base, engine
from models import account_snapshot, audit, fill, order, position, strategy, user  # noqa: F401
from routers.auth import router as auth_router
from routers.strategy import router as strategy_router
from routers.trade import router as trade_router
from routers.ws import router as ws_router

app = FastAPI(title="Kabushiki Demo Trade API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(strategy_router)
app.include_router(trade_router)
app.include_router(ws_router)


@app.get("/health")
def health():
    return {"status": "ok"}
