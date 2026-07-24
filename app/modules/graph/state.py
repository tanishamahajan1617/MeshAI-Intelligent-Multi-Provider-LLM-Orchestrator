from __future__ import annotations

from typing import TypedDict
from uuid import UUID

from langchain_core.messages import AIMessage

from app.intelligence.intent.schema import IntentAnalysis
from app.intelligence.routing.schema import RoutingResult
from app.intelligence.candidate.schema import CandidateModel
from datetime import datetime

from app.llm.schema.discovery import ProviderDiscoveryResult
from app.llm.types import Provider
from app.intelligence.evaluation.schema import EvaluationResult
from app.modules.conversation.models.message import Message
from app.modules.provider_management.models.user_api_key import UserAPIKey


class GatewayState(TypedDict):
    """
    Shared state passed between all LangGraph agents.
    """

    # Request
    user_id: UUID
    conversation_id: UUID
    query: str

    temperature: float | None
    max_tokens: int | None

    # Intent
    intent: IntentAnalysis | None

    # Provider Discovery
    discovered_models: list[ProviderDiscoveryResult]

    # Routing
    routing: RoutingResult | None

    # Ordered candidates for retry/fallback
    candidate_queue: list[CandidateModel]

    # Selected API key
    selected_key: UserAPIKey | None

    # LLM Response
    response: AIMessage | None

    # Persisted assistant message
    assistant_message: Message | None

    # Retry/Fallback State
    retry_count: int
    failed_providers: list[Provider]
    last_error: str | None

    #evaluation
    evaluation: EvaluationResult | None

    #execution tokens
     
    started_at: datetime
    completed_at: datetime | None

    input_tokens: int
    output_tokens: int
    total_tokens: int

    estimated_cost: float
    latency_ms: float
    assistant_db_message: Message | None

        