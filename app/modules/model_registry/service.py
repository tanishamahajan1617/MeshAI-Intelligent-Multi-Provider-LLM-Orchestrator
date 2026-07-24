from __future__ import annotations

from app.llm.types import Provider
from app.llm.schema.discovery import DiscoveredModel
from app.modules.model_registry.enums import (
    ModelCapability,
    ModelStatus,
)
from app.modules.model_registry.models import ModelRegistry
from app.modules.model_registry.repository import (
    ModelRegistryRepository,
)


class ModelRegistryService:
    """Business logic for the Model Registry."""

    def __init__(
        self,
        repository: ModelRegistryRepository,
    ) -> None:
        self._repository = repository

    async def sync_models(
        self,
        provider: Provider,
        discovered_models: list[DiscoveredModel],
    ) -> None:
        """
        Synchronize discovered provider models with the registry.
        """

        for discovered_model in discovered_models:

            existing = await self._repository.get_by_provider_and_model(
                provider=provider,
                model_id=discovered_model.model,
            )

            if existing:
                existing.is_active = True
                await self._repository.update(existing)
                continue

            registry_model = ModelRegistry(
                provider=provider,
                model_id=discovered_model.model,
                capability=ModelCapability.UNKNOWN,
                status=ModelStatus.UNVERIFIED,
                is_active=True,
            )

            await self._repository.create(registry_model)

    async def list_by_provider(
        self,
        provider: Provider,
    ) -> list[ModelRegistry]:
        return await self._repository.list_by_provider(provider)

    async def list_all(self) -> list[ModelRegistry]:
        return await self._repository.list_all()