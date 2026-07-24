from __future__ import annotations
from uuid import UUID
from app.intelligence.candidate.service import CandidateGeneratorService
from app.intelligence.intent.service import IntentAnalyzerService
from app.intelligence.routing.schema import RoutingResult
from app.intelligence.ranking.service import RankingEngineService
from app.llm.discovery.config import DiscoveryConfig
from app.llm.discovery.service import ModelDiscoveryService as DiscoveryService
from app.modules.provider_management.repositories import UserAPIKeyRepository

class RoutingService:


    """
    Orchestrates MeshAI's intelligent routing pipeline.

    Workflow:
        1. Analyze user intent
        2. Discover available models
        3. Generate candidate models
        4. Rank candidates
        5. Return routing decision
    """
    def __init__(
        self,
        *,
        intent_service: IntentAnalyzerService,
        discovery_service: DiscoveryService,
        candidate_service: CandidateGeneratorService,
        ranking_service: RankingEngineService,
        api_key_repository: UserAPIKeyRepository,
    ) -> None:

        self._intent_service = intent_service
        self._discovery_service = discovery_service
        self._candidate_service = candidate_service
        self._ranking_service = ranking_service
        self._api_key_repository = api_key_repository

    async def route(
    self,
    *,
    user_id: UUID,
    query: str,
) -> RoutingResult:

    # Step 1: Load active API keys
     api_keys = await self._api_key_repository.list_active_keys(
        user_id
     )

    # Step 2: Analyze intent
     intent = await self._intent_service.analyze(
        query=query,
    )

    # Step 3: Discover models
     discovered_models = await self._discovery_service.discover(
        api_keys=api_keys,
    )

    # Step 4: Generate candidates
     candidates = await self._candidate_service.generate(
        intent=intent,
        discovered_models=discovered_models,
    )

    # Step 5: Rank candidates
     decision = await self._ranking_service.rank(
        query=query,
        intent=intent,
        candidates=candidates,
    )
     
     print("\n==============================")
     print("DISCOVERED:", discovered_models)
     print("CANDIDATES:", candidates.model_dump())
     print("DECISION:", decision.model_dump())
     print("==============================\n")

    # Step 6: Return routing result
     return RoutingResult(
        intent=intent,
        candidates=candidates,
        decision=decision,
    )