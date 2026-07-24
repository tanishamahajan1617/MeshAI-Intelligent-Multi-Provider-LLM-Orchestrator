from __future__ import annotations

from app.modules.graph.agents.base import BaseAgent
from app.modules.graph.state import GatewayState
from app.intelligence.candidate.schema import CandidateList



from app.intelligence.candidate.service import CandidateGeneratorService
from app.intelligence.ranking.service import RankingEngineService
from app.modules.key_selection.services.key_selection_service import (
    KeySelectionService,
)


class ProviderSelectionAgent(BaseAgent):
    """
    Select the best provider, model, and API key.

    Responsibilities:
    - Generate candidate models
    - Rank candidates
    - Select the API key
    """

    def __init__(
        self,
        candidate_service: CandidateGeneratorService,
        ranking_service: RankingEngineService,
        key_selection_service: KeySelectionService,
    ) -> None:

        self._candidate_service = candidate_service
        self._ranking_service = ranking_service
        self._key_selection_service = key_selection_service

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:

        # Generate candidate models
        candidate_queue = await self._candidate_service.generate(
            intent=state["intent"],
            discovered_models=state["discovered_models"],
        )

        # Rank candidates
        routing = await self._ranking_service.rank(
            query=state["query"],
            intent=state["intent"],
            candidates=candidate_queue,
        )

        # Remove selected routing from queue

        remaining_candidates = [
            candidate
            for candidate in candidate_queue.candidates
            if not (
                candidate.provider == routing.provider
                and candidate.model == routing.model
            )
        ]

        # Select API key
        selected_key = await self._key_selection_service.select_key(
    user_id=state["user_id"],
    provider=routing.provider.value,
)
        return {
            **state,
            "routing": routing,
            "selected_key": selected_key,
            "candidate_queue": CandidateList(
                candidates=remaining_candidates,
            ),
        }