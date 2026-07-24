from __future__ import annotations

from app.intelligence.candidate.schema import (
    CandidateList,
    CandidateModel,
)
from app.intelligence.intent.schema import IntentAnalysis
from app.llm.schema.discovery import ProviderDiscoveryResult
from app.modules.model_registry.service import (
    ModelRegistryService,
)
from app.modules.model_registry.enums import (
    ModelCapability,
    ModelStatus,
)


class CandidateGeneratorService:
    """
    Generates candidate models for the ranking engine.
    """

    def __init__(
        self,
        model_registry_service: ModelRegistryService,
    ) -> None:
        self._model_registry_service = model_registry_service

    async def generate(
        self,
        intent: IntentAnalysis,
        discovered_models: list[ProviderDiscoveryResult],
    ) -> CandidateList:

        candidates: list[CandidateModel] = []

        for provider_result in discovered_models:

            registry_models = (
                await self._model_registry_service.list_by_provider(
                    provider_result.provider
                )
            )

            registry_lookup = {
                model.model_id: model
                for model in registry_models
            }

            for discovered_model in provider_result.models:

                metadata = registry_lookup.get(
                    discovered_model.model,
                )

                if metadata is None:
                    continue

                if not metadata.is_active:
                    continue

                if metadata.status != ModelStatus.VERIFIED:
                    continue

                if metadata.capability != ModelCapability.CHAT:
                    continue

                candidates.append(
                    CandidateModel(
                        provider=provider_result.provider,
                        model=discovered_model.model,
                    )
                )

        return CandidateList(
            candidates=candidates,
        )