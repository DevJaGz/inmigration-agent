import asyncio
import logging
from typing import AsyncGenerator
from google.adk.agents.base_agent import BaseAgent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events.event import Event
from src.ai.agents.inmigrantion.custom_loop_agent import CustomLoopAgent

# Configure logging
logging.basicConfig(level=logging.INFO)


class MockAgent(BaseAgent):
    def __init__(self, name):
        super().__init__(name=name, description="Mock Agent")

    async def _run_live_impl(
        self, ctx: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        yield Event(
            source=self.name,
            type="test_event",
            data={"message": f"Hello from {self.name}"},
        )


async def main():
    mock_agent = MockAgent("mock_agent")
    loop_agent = CustomLoopAgent(
        name="loop_agent",
        sub_agents=[mock_agent],
        description="Test Loop Agent",
        max_iterations=2,
    )

    from unittest.mock import MagicMock

    # Mock dependencies for InvocationContext
    mock_session_service = MagicMock()
    mock_session = MagicMock()

    ctx = InvocationContext(
        session_service=mock_session_service,
        invocation_id="test_invocation",
        agent=loop_agent,
        session=mock_session,
    )

    print("Starting live run...")
    async for event in loop_agent.run_live(ctx):
        print(f"Received event: {event.source} - {event.type}")
    print("Live run finished.")


if __name__ == "__main__":
    asyncio.run(main())
