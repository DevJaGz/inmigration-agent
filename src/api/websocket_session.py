import asyncio
from fastapi import WebSocket
from src.logs import log_service
from .messages import MessageService


class WebSocketSession:
    def __init__(self, websocket: WebSocket, message_service: MessageService):
        self.websocket = websocket
        self.message_service = message_service
        self._tasks = []

    async def run(self) -> None:
        """Run the websocket session"""
        await self._accept_connection()
        await self._start_tasks()

    async def _accept_connection(self) -> None:
        """Accept the websocket connection"""
        try:
            await self.websocket.accept()
        except Exception as exc:
            log_service.exception("Failed to accept websocket connection")
            raise exc

    async def _start_tasks(self) -> None:
        """Start the websocket tasks"""
        self._tasks = [
            asyncio.create_task(self._outgoing(), name="ws_outgoing"),
            asyncio.create_task(self._incoming(), name="ws_incoming"),
        ]
        try:
            done, _ = await asyncio.wait(
                self._tasks, return_when=asyncio.FIRST_EXCEPTION
            )
            for task in done:
                if task.exception():
                    raise task.exception()
        finally:
            await self.shutdown()

    async def _incoming(self) -> None:
        """Handle incoming websocket messages"""
        try:
            while True:
                message = await self.websocket.receive()
                self.message_service.queue_message(message)
        except Exception as exc:
            log_service.exception("Failed to receive websocket message")
            raise exc

    async def _outgoing(self) -> None:
        """Handle outgoing websocket messages"""
        try:
            async for message in self.message_service.messages():
                message_json = message.model_dump_json(exclude_none=True, by_alias=True)
                await self.websocket.send_text(message_json)
        except Exception as exc:
            log_service.exception("Failed to send websocket message")
            raise exc

    async def shutdown(self) -> None:
        """Handle websocket session shutdown"""
        # cancel remaining tasks and gather
        for task in self._tasks:
            if not task.done():
                task.cancel()
        await asyncio.gather(*self._tasks, return_exceptions=True)

        # attempt to close websocket if not already closed
        try:
            await self.websocket.close()
        except Exception:
            pass

        # per-connection cleanup
        try:
            self.message_service.cleanup()
        except Exception:
            log_service.exception("message_service cleanup failed")
