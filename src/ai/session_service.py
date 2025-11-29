from google.adk.sessions import InMemorySessionService, Session
from typing import Any


class SessionService(InMemorySessionService):
    _session: Session | None = None

    async def get_or_create_session(
        self,
        app_name: str,
        user_id: str,
        session_id: str,
    ) -> Session:
        session = await self.get_session(
            app_name=app_name, user_id=user_id, session_id=session_id
        )
        if not session:
            session = await self.create_session(
                app_name=app_name, user_id=user_id, session_id=session_id
            )
        self._session = session
        return session

    def get_state(self):
        return self._session.state

    def patch_state(self, property: str, value: Any):
        self._session.state[property] = value


session_service = SessionService()
