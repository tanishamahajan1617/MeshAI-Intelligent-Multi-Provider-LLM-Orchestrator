from sqlalchemy.ext.asyncio import AsyncSession

from app.common.security.encryption import encryption_service

# Intelligence
from app.intelligence.intent.dependencies import (
    get_intent_analyzer_service,
)
from app.intelligence.ranking.dependencies import (
    get_ranking_engine_service,
)
from app.intelligence.candidate.service import (
    CandidateGeneratorService,
)

# Discovery
from app.llm.discovery.service import (
    ModelDiscoveryService,
)
from app.llm.factory import LLMFactory

# Graph
from app.modules.graph.dependencies import GraphDependencies
from app.modules.graph.builders import GatewayGraphBuilder

# Conversation
from app.modules.conversation.repositories import (
    ConversationRepository,
    MessageRepository,
)
from app.modules.conversation.services import (
    ConversationService,
)

# Provider Management
from app.modules.provider_management.repositories import (
    ProviderRepository,
    UserAPIKeyRepository,
)
from app.modules.provider_management.services import (
    ProviderService,
)

# Key Selection
from app.modules.key_selection.services.key_selection_service import (
    KeySelectionService,
)

# Model Registry
from app.modules.model_registry.repository import (
    ModelRegistryRepository,
)
from app.modules.model_registry.service import (
    ModelRegistryService,
)


def get_gateway_graph(db: AsyncSession):

    # ==========================================================
    # Repositories
    # ==========================================================
    conversation_repository = ConversationRepository(db)
    message_repository = MessageRepository(db)

    provider_repository = ProviderRepository(db)
    user_api_key_repository = UserAPIKeyRepository(db)

    model_registry_repository = ModelRegistryRepository(db)

    # ==========================================================
    # Services
    # ==========================================================
    conversation_service = ConversationService(
        conversation_repository=conversation_repository,
        message_repository=message_repository,
    )

    provider_service = ProviderService(
        repository=provider_repository,
    )

    model_registry_service = ModelRegistryService(
        repository=model_registry_repository,
    )

    key_selection_service = KeySelectionService(
        provider_service=provider_service,
        repository=user_api_key_repository,
    )

    discovery_service = ModelDiscoveryService(
        encryption_service=encryption_service,
        model_registry_service=model_registry_service,
    )

    candidate_service = CandidateGeneratorService(
        model_registry_service=model_registry_service,
    )

    # ==========================================================
    # Graph Dependencies
    # ==========================================================
    graph_dependencies = GraphDependencies(
        intent_service=get_intent_analyzer_service(),
        discovery_service=discovery_service,
        api_key_repository=user_api_key_repository,
        candidate_service=candidate_service,
        ranking_service=get_ranking_engine_service(),
        key_selection_service=key_selection_service,
        conversation_service=conversation_service,
        encryption_service=encryption_service,
        llm_factory=LLMFactory(),
    )

    return GatewayGraphBuilder(graph_dependencies).build()