from typing import AsyncGenerator, MutableMapping, Any
from google.adk.agents.live_request_queue import LiveRequestQueue
from src.ai import runner_service
from .message_adapter import (
    message_adapter,
    Message,
    MessageImage,
    MessageAudio,
    MessageText,
)


class MessageService:
    def __init__(
        self, user_id: str, session_id: str, live_request_queue=LiveRequestQueue()
    ):
        self.user_id = user_id
        self.session_id = session_id
        self.live_request_queue = live_request_queue

    def queue_message(self, data: MutableMapping[str, Any]) -> None:
        message = message_adapter.from_incoming(data)
        if not message:
            return
        elif isinstance(message, MessageImage) | isinstance(message, MessageAudio):
            blob = message.blob
            self.live_request_queue.send_realtime(blob)
        elif isinstance(message, MessageText):
            content = message.content
            self.live_request_queue.send_content(content)

    async def messages(self) -> AsyncGenerator[Message, None]:
        raw_messages = await runner_service.run_live(
            user_id=self.user_id,
            session_id=self.session_id,
            live_request_queue=self.live_request_queue,
        )
        async for raw_message in raw_messages:
            message = message_adapter.to_outgoing(raw_message)
            if not message:
                continue
            yield message

    def cleanup(self):
        self.live_request_queue.close()
