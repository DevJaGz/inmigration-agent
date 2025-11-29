from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.config import CONFIG
from src.logs import log_service
from .websocket_session import WebSocketSession
from .messages import MessageService

app = FastAPI(title="ADK Agent API")
app.mount("/public", StaticFiles(directory=CONFIG.PUBLIC_DIR), name="public")


@app.get("/")
async def root() -> FileResponse:
    """Serve the index.html page."""
    index_file = CONFIG.PUBLIC_DIR / "index.html"
    return FileResponse(index_file)


@app.websocket("/{user_id}/{session_id}")
async def websocket_endpoint(
    websocket: WebSocket, user_id: str, session_id: str
) -> None:
    """WebSocket endpoint for bidirectional streaming"""
    message_service = MessageService(user_id=user_id, session_id=session_id)
    websocket_session = WebSocketSession(
        websocket,
        message_service=message_service,
    )

    try:
        await websocket_session.run()
        log_service.debug("asyncio.gather completed normally")
    except WebSocketDisconnect:
        await websocket_session.shutdown()
        log_service.debug("WebSocket disconnected")
    except Exception as e:
        log_service.error(f"Unexpected error in streaming tasks: {e}", exc_info=True)
