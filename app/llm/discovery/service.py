from __future__ import annotations

import asyncio
import logging

from app.common.security.encryption import EncryptionService
from app.llm.discovery.config import DiscoveryConfig
from app.llm.discovery.registry import discovery_registry
from app.llm.schema.discovery import ProviderDiscoveryResult
from app.llm.types import Provider as LLMProvider
from app.modules.model_registry.service import ModelRegistryService
from app.modules.provider_management.models import UserAPIKey

logger = logging.getLogger(__name__)


class ModelDiscoveryService:
    """
    Service responsible for discovering models from all configured providers
    and synchronizing them with the Model Registry.
    """

    def __init__(
        self,
        encryption_service: EncryptionService,
        model_registry_service: ModelRegistryService,
    ) -> None:
        self._encryption_service = encryption_service
        self._model_registry_service = model_registry_service

    async def discover(
        self,
        api_keys: list[UserAPIKey],
    ) -> list[ProviderDiscoveryResult]:

        tasks: list[asyncio.Future] = []

        for api_key in api_keys:
            provider = LLMProvider(api_key.provider.name.lower())

            try:
                discovery = discovery_registry.get(provider)
            except Exception as exc:
                logger.warning(
                    "Skipping provider %s: %s",
                    provider.value,
                    exc,
                )
                continue

            decrypted_key = self._encryption_service.decrypt(
                api_key.encrypted_api_key
            )

            logger.info(
                "Discovering models | provider=%s | key=%s...",
                provider.value,
                decrypted_key[:8],
            )

            config = DiscoveryConfig(
                provider=provider,
                api_key=decrypted_key,
            )

            tasks.append(discovery.discover(config))

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True,
        )

        discovered_models: list[ProviderDiscoveryResult] = []

        for result in results:

            if isinstance(result, Exception):
                logger.exception("Model discovery failed.", exc_info=result)
                raise result

            logger.info(
                "Discovered %d models from %s",
                len(result.models),
                result.provider.value,
            )

            # Synchronize discovered models with registry
            await self._model_registry_service.sync_models(
                provider=result.provider,
                discovered_models=result.models,
            )

            logger.info(
                "Synchronized %d models for provider %s.",
                len(result.models),
                result.provider.value,
            )

            discovered_models.append(result)

        logger.info(
            "Successfully discovered %d providers.",
            len(discovered_models),
        )

        return discovered_models