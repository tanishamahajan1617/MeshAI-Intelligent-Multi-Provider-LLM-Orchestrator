from fastapi import Depends

from app.intelligence.intent.dependencies import get_intent_analyzer_service
from app.intelligence.intent.service import IntentAnalyzerService

from app.intelligence.candidate.dependencies import (
    get_candidate_generator_service,
)
from app.intelligence.candidate.service import CandidateGeneratorService

from app.intelligence.ranking.dependencies import get_ranking_engine_service
from app.intelligence.ranking.service import RankingEngineService

from app.llm.discovery.dependencies import get_model_discovery_service
from app.llm.discovery.service import ModelDiscoveryService

from app.modules.provider_management.dependencies import (
    get_user_api_key_repository,
)
from app.modules.provider_management.repositories.userAPIkey_repository import (
    UserAPIKeyRepository,
)

from app.intelligence.routing.service import RoutingService

def get_routing_service(
    intent_service: IntentAnalyzerService = Depends(
        get_intent_analyzer_service,
    ),
    discovery_service: ModelDiscoveryService = Depends(
        get_model_discovery_service,
    ),
    candidate_service: CandidateGeneratorService = Depends(
        get_candidate_generator_service,
    ),
    ranking_service: RankingEngineService = Depends(
        get_ranking_engine_service,
    ),
    api_key_repository: UserAPIKeyRepository = Depends(
        get_user_api_key_repository,
    ),
) -> RoutingService:
    return RoutingService(
        intent_service=intent_service,
        discovery_service=discovery_service,
        candidate_service=candidate_service,
        ranking_service=ranking_service,
        api_key_repository=api_key_repository,
    )