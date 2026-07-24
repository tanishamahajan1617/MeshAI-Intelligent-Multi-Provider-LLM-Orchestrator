from __future__ import annotations

from app.modules.graph.agents.base import BaseAgent
from app.modules.graph.state import GatewayState

from app.modules.conversation.services.conversation_service import (
    ConversationService,
)


class PersistenceAgent(BaseAgent):
    """
    Persist the conversation after successful execution.

    Responsibilities:
    - Save user message
    - Save assistant message
    - Update conversation metadata
    """

    def __init__(
        self,
        conversation_service: ConversationService,
    ) -> None:
        self._conversation_service = conversation_service

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:
        user_message = await self._conversation_service.add_user_message(
            conversation_id=state["conversation_id"],
            content=state["query"],
        )

        assistant_message = await self._conversation_service.add_assistant_message(
            conversation_id=state["conversation_id"],
            content=state["assistant_message"],
        )

        return {
            **state,
            "assistant_db_message": assistant_message,
        }

      
