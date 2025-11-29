from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.callback_context import CallbackContext
from src.config import GEMINI_MODEL_CODE
from src.logs import log_service
from . import prompt
from ..tools.update_state import update_state


def before_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("🤖 [AGENT START] sythesizer_agent: Synthesizing immigration case")


def after_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [AGENT COMPLETE] sythesizer_agent")


def before_model_callback(callback_context: CallbackContext, **kwargs) -> None:
    log_service.info("🤖 [MODEL START] sythesizer_agent: Synthesizing immigration case")


def after_model_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [MODEL COMPLETE] sythesizer_agent")


sythesizer_agent = LlmAgent(
    model=GEMINI_MODEL_CODE.GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025.value,
    name="sythesizer_agent",
    description="Synthesizes the user's immigration case.",
    output_key="synthesis",
    tools=[update_state],
    instruction=prompt.SYTHESIZER_AGENT_INSTRUCTION,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_model_callback=before_model_callback,
    after_model_callback=after_model_callback,
)
