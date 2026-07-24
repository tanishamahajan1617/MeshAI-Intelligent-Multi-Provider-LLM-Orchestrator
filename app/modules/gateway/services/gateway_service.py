from uuid import UUID

from langgraph.graph.state import CompiledStateGraph

from app.modules.graph.state import GatewayState
from app.modules.conversation.services import ConversationService
from app.modules.gateway.schemas import ChatRequest, ChatResponse


class GatewayService:
    def __init__(
        self,
        conversation_service: ConversationService,
        gateway_graph: CompiledStateGraph,
    ) -> None:
        self._conversation_service = conversation_service
        self._gateway_graph = gateway_graph

    async def chat(
        self,
        user_id: UUID,
        request: ChatRequest,
    ) -> ChatResponse:

        # ---------------------------------------------------------
        # Resolve conversation
        # ---------------------------------------------------------
        conversation = await self._resolve_conversation(
            user_id=user_id,
            conversation_id=request.conversation_id,
        )

       
        # ---------------------------------------------------------
        # Initial Graph State
        # ---------------------------------------------------------
        state: GatewayState = {
            "user_id": user_id,
            "conversation_id": conversation.id,
            "query": request.message,

            "temperature": request.temperature,
            "max_tokens": request.max_tokens,

            "intent": None,
            "discovered_models": [],
            "routing": None,
            "candidate_queue": [],
            "selected_key": None,

            "response": None,
            "assistant_message": None,

            # Retry state
            "retry_count": 0,
            "failed_providers": [],
            "last_error": None,
        }
        # ---------------------------------------------------------
        # Execute LangGraph
        # ---------------------------------------------------------
        result: GatewayState = await self._gateway_graph.ainvoke(
            state
        )

        # ---------------------------------------------------------
        # Return API Response
        # ---------------------------------------------------------
        return ChatResponse(
        conversation_id=conversation.id,
        message_id=result["assistant_db_message"].id,
        content=result["assistant_message"],
        provider=result["routing"].provider,
        model=result["routing"].model,
        created_at=result["assistant_db_message"].created_at,
    )
    async def _resolve_conversation(
        self,
        user_id: UUID,
        conversation_id: UUID | None,
    ):
        return await self._conversation_service.get_or_create_conversation(
            user_id=user_id,
            conversation_id=conversation_id,
        )