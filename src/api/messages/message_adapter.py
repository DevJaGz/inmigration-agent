import json
import base64
from enum import Enum
from typing import Union, MutableMapping, Any, Optional
from pydantic import BaseModel
from google.genai import types
from google.adk.events import Event


class MessageType(str, Enum):
    AUDIO = "AUDIO"
    IMAGE = "IMAGE"
    TEXT = "TEXT"
    AUDIO_B64 = "AUDIO_B64"
    IMAGE_B64 = "IMAGE_B64"
    MARKER = "MARKER"


class MessageAudio(BaseModel):
    type: MessageType = MessageType.AUDIO
    blob: types.Blob


class MessageAudioB64(BaseModel):
    type: MessageType = MessageType.AUDIO_B64
    mime_type: str
    audio: str


class MessageImage(BaseModel):
    type: MessageType = MessageType.IMAGE
    blob: types.Blob


class MessageImageB64(BaseModel):
    type: MessageType = MessageType.IMAGE_B64
    mime_type: str
    image: str


class MessageMarker(BaseModel):
    type: MessageType = MessageType.MARKER
    data: MarkerData


class MarkerData(BaseModel):
    turn_complete: bool = False
    interrupted: Optional[bool] = None


class MessageText(BaseModel):
    type: MessageType = MessageType.TEXT
    content: types.Content


Message = Union[
    MessageAudio,
    MessageText,
    MessageImage,
    MessageMarker,
    MessageAudioB64,
    MessageImageB64,
]


class MessageAdapter:
    def from_incoming(self, message: MutableMapping[str, Any]) -> Message:
        if "bytes" in message:
            audio_data = message["bytes"]
            audio_blob = types.Blob(mime_type="audio/pcm;rate=16000", data=audio_data)

            return MessageAudio(blob=audio_blob)

        elif "text" in message:
            text_data = message["text"]
            json_message = json.loads(text_data)

            if json_message.get("type") == "text":
                content = types.Content(parts=[types.Part(text=json_message["text"])])
                return MessageText(content=content)

            elif json_message.get("type") == "image":
                import base64

                image_data = base64.b64decode(json_message["data"])
                mime_type = json_message.get("mimeType", "image/jpeg")

                image_blob = types.Blob(mime_type=mime_type, data=image_data)
                return MessageImage(blob=image_blob)

        raise ValueError(f"Invalid message: {message}")

    def to_outgoing(self, event: Event) -> Message | None:
        if event.turn_complete or event.interrupted:
            marker_data = MarkerData(
                turn_complete=bool(event.turn_complete),
                interrupted=bool(event.interrupted),
            )
            return MessageMarker(data=marker_data)

        part: type.Part = (
            event.content and event.content.parts and event.content.parts[0]
        )

        if not part:
            return None

        is_audio = part.inline_data and part.inline_data.mime_type.startswith(
            "audio/pcm"
        )
        if is_audio:
            audio_data = part.inline_data and part.inline_data.data
            if audio_data:
                audio = base64.b64encode(audio_data).decode("ascii")
                return MessageAudioB64(audio=audio, mime_type="audio/pcm")

        if part.text and event.partial:
            content = types.Content(parts=[types.Part(text=part.text)])
            return MessageText(content=content)


message_adapter = MessageAdapter()
