from asyncio import Event
from google.adk.runners import Runner
from google.adk.agents.run_config import RunConfig, StreamingMode
from google.genai import types
from google.adk.agents.live_request_queue import LiveRequestQueue
from typing import AsyncGenerator
from src.config import CONFIG, GEMINI_MODELS
from .session_service import session_service
from .agents import root_agent


class RunnerService:
    def __init__(self):
        self._runner = Runner(
            app_name=CONFIG.APP_NAME, agent=root_agent, session_service=session_service
        )

    async def run_live(
        self, user_id: str, session_id: str, live_request_queue: LiveRequestQueue
    ) -> AsyncGenerator[Event, None]:
        session = await session_service.get_or_create_session(
            app_name=CONFIG.APP_NAME, user_id=user_id, session_id=session_id
        )
        run_config = self._get_config()
        return self._runner.run_live(
            user_id=user_id,
            session_id=session_id,
            live_request_queue=live_request_queue,
            run_config=run_config,
            session=session,
        )

    def _get_config(self) -> RunConfig:
        voice_config = types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfigDict(voice_name="Sulafat")
        )
        speech_config = types.SpeechConfig(voice_config=voice_config)

        model_code: str = root_agent.model

        config = GEMINI_MODELS[model_code]

        # Safely check support_audio
        is_native_audio = bool(config.input.support_audio) and bool(
            config.output.support_audio
        )

        response_modalities = [types.Modality.TEXT]
        input_audio_transcription = None
        output_audio_transcription = None

        if is_native_audio:
            response_modalities = [types.Modality.AUDIO]
            input_audio_transcription = types.AudioTranscriptionConfig()
            output_audio_transcription = types.AudioTranscriptionConfig()

        run_config = RunConfig(
            streaming_mode=StreamingMode.BIDI,
            response_modalities=response_modalities,
            input_audio_transcription=input_audio_transcription,
            output_audio_transcription=output_audio_transcription,
            session_resumption=types.SessionResumptionConfig(),
            speech_config=speech_config,
        )
        return run_config


runner_service = RunnerService()
