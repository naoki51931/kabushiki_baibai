import asyncio
from datetime import datetime

from fastapi import APIRouter, WebSocket

router = APIRouter(prefix="/ws", tags=["ws"])


@router.websocket("/live")
async def live_updates(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            await websocket.send_json(
                {
                    "timestamp": datetime.utcnow().isoformat(),
                    "type": "heartbeat",
                    "message": "live",
                }
            )
            await asyncio.sleep(2)
    except Exception:
        await websocket.close()
