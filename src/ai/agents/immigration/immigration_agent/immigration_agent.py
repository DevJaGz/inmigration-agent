from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.callback_context import CallbackContext
from src.config import GEMINI_MODEL_CODE
from src.logs import log_service

from . import prompt
from ..tools.update_state import update_state


def before_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("🤖 [AGENT START] immigration_agent: Assess case completeness")


def after_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [AGENT COMPLETE] immigration_agent")


def before_model_callback(callback_context: CallbackContext, **kwargs) -> None:
    log_service.info("🤖 [MODEL START] immigration_agent: Assess case completeness")


def after_model_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [MODEL COMPLETE] immigration_agent")


immigration_agent = LlmAgent(
    model=GEMINI_MODEL_CODE.GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025.value,
    name="immigration_agent",
    description="Assess case completeness and either gather additional information or delegate to research pipeline.",
    instruction=prompt.IMMIGRATION_AGENT_INSTRUCTION,
    tools=[update_state],
    output_key="user_case_context",
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_model_callback=before_model_callback,
    after_model_callback=after_model_callback,
)
