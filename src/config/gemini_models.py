from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional


class GEMINI_MODEL_CODE(Enum):
    GEMINI_2_5_FLASH = "gemini-2.5-flash"
    GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025 = "gemini-2.0-flash-exp"


class GeminiCapability(BaseModel):
    token_limit: int = Field(default=0)  # Required
    support_audio: Optional[bool] = None
    support_video: Optional[bool] = None
    support_text: Optional[bool] = None
    support_image: Optional[bool] = None


class GeminiModelConfig(BaseModel):
    input: GeminiCapability
    output: GeminiCapability


GEMINI_MODELS = {
    GEMINI_MODEL_CODE.GEMINI_2_5_FLASH.value: GeminiModelConfig(
        input=GeminiCapability(
            token_limit=1_048_576,
            support_audio=True,
            support_image=True,
            support_video=True,
            support_text=True,
        ),
        output=GeminiCapability(
            token_limit=65_536,
            support_text=True,
        ),
    ),
    GEMINI_MODEL_CODE.GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025.value: GeminiModelConfig(
        input=GeminiCapability(
            token_limit=131_072,
            support_audio=True,
            support_video=True,
            support_text=True,
        ),
        output=GeminiCapability(
            token_limit=8_192,
            support_text=True,
            support_audio=True,
        ),
    ),
}
