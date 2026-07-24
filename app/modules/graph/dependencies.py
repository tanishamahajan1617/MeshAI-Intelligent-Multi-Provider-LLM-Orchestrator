from dataclasses import dataclass

from app.intelligence.intent.service import IntentAnalyzerService
from app.llm.discovery.service import ModelDiscoveryService
from app.modules.provider_management.repositories import UserAPIKeyRepository

from app.intelligence.candidate.service import CandidateGeneratorService
from app.intelligence.ranking.service import RankingEngineService

from app.modules.key_selection.services.key_selection_service import (
    KeySelectionService,
)

from app.modules.conversation.services.conversation_service import (
    ConversationService,
)

from app.llm.factory import LLMFactory

from app.common.security.encryption import EncryptionService


@dataclass(slots=True)
class GraphDependencies:

    intent_service: IntentAnalyzerService

    discovery_service: ModelDiscoveryService

    api_key_repository: UserAPIKeyRepository

    candidate_service: CandidateGeneratorService

    ranking_service: RankingEngineService

    key_selection_service: KeySelectionService

    conversation_service: ConversationService

    encryption_service: EncryptionService

    llm_factory: LLMFactory