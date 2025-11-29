from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.tools import google_search
from src.config import GEMINI_MODEL_CODE
from src.logs import log_service
from . import prompt
from ..tools.update_state import update_state


def before_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("🤖 [AGENT START] legal_sources_agent: Searching legal sources")


def after_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [AGENT COMPLETE] legal_sources_agent")


def before_model_callback(callback_context: CallbackContext, **kwargs) -> None:
    log_service.info("🤖 [MODEL START] legal_sources_agent: Searching legal sources")


def after_model_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [MODEL COMPLETE] legal_sources_agent")


legal_sources_agent = LlmAgent(
    model=GEMINI_MODEL_CODE.GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025.value,
    name="legal_sources_agent",
    description="Search for legal sources related to the user's immigration case.",
    instruction=prompt.LEGAL_SOURCES_AGENT_INSTRUCTION,
    tools=[google_search, update_state],
    output_key="legal_sources",
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_model_callback=before_model_callback,
    after_model_callback=after_model_callback,
)
