from __future__ import annotations

from app.modules.graph.agents.base import BaseAgent
from app.modules.graph.state import GatewayState

from app.modules.conversation.services.conversation_service import ConversationService
from app.common.security.encryption import EncryptionService
from app.llm.factory import LLMFactory
from app.llm.types import LLMConfig


class ExecutionAgent(BaseAgent):
    """
    Executes the selected provider/model.

    Responsibilities:
    - Decrypt API key
    - Create provider client
    - Invoke the LLM
    - Return response
    """

    def __init__(
        self,
        conversation_service: ConversationService,
        encryption_service: EncryptionService,
        llm_factory: LLMFactory,
    ) -> None:

        self._conversation_service = conversation_service
        self._encryption_service = encryption_service
        self._llm_factory = llm_factory

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:

        routing = state["routing"]
        selected_key = state["selected_key"]

        decrypted_key = self._encryption_service.decrypt(
            selected_key.encrypted_api_key,
        )

        config = LLMConfig(
            provider=routing.provider,
            model=routing.model,
            api_key=decrypted_key,
            temperature=state["temperature"],
            max_tokens=state["max_tokens"],
        )

        llm = self._llm_factory.create(config)

        response = await llm.ainvoke(
            state["query"],
        )

        assistant_message = (
            response.content
            if hasattr(response, "content")
            else str(response)
        )

        return {
            **state,
            "response": response,
            "assistant_message": assistant_message,
        }