from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from google.adk.agents.callback_context import CallbackContext
from src.config import GEMINI_MODEL_CODE
from src.logs import log_service
from ..immigration_agent.immigration_agent import immigration_agent
from ..authoritative_gov_sources_agent.authoritative_gov_sources_agent import (
    authoritative_gov_sources_agent,
)
from ..legal_sources_agent.legal_sources_agent import legal_sources_agent
from ..sythesizer_agent.sythesizer_agent import sythesizer_agent
from . import prompt


def before_agent_callback(callback_context: CallbackContext) -> None:
    state = callback_context.state
    state["user_case_context"] = ""
    state["legal_sources"] = ""
    state["authoritative_gov_sources"] = ""
    state["quality_suggestions"] = ""
    state["stop_iteration"] = "False"
    state["synthesis"] = ""
    log_service.info("🤖 [AGENT START] root_agent: Router agent")


def after_agent_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [AGENT COMPLETE] root_agent")


def before_model_callback(callback_context: CallbackContext, **kwargs) -> None:
    log_service.info("🤖 [MODEL START] root_agent: Router agent")


def after_model_callback(callback_context: CallbackContext) -> None:
    log_service.info("✅ [MODEL COMPLETE] root_agent")


root_agent = LlmAgent(
    model=GEMINI_MODEL_CODE.GEMINI_2_5_FLASH_NATIVE_AUDIO_PREVIEW_09_2025.value,
    name="root_agent",
    description="Router agent.",
    instruction=prompt.ROOT_AGENT_INSTRUCTION,
    tools=[
        AgentTool(agent=immigration_agent),
        AgentTool(agent=authoritative_gov_sources_agent),
        AgentTool(agent=legal_sources_agent),
        AgentTool(agent=sythesizer_agent),
    ],
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_model_callback=before_model_callback,
    after_model_callback=after_model_callback,
)
