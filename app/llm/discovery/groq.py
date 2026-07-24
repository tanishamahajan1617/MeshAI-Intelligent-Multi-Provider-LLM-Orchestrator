from __future__ import annotations

from groq import AsyncGroq

from app.llm.discovery.base import BaseModelDiscovery
from app.llm.discovery.config import DiscoveryConfig
from app.llm.schema.discovery import (
    DiscoveredModel,
    ProviderDiscoveryResult,
)

class GroqDiscovery(BaseModelDiscovery):
    def __init__(self) -> None:
        self._client_cls = AsyncGroq

    async def discover(
    self,
    config: DiscoveryConfig,
  ) -> ProviderDiscoveryResult:

        print("Provider:", config.provider)
        print("Key prefix:", config.api_key[:10])

        client = AsyncGroq(api_key=config.api_key)

        response = await client.models.list()

        print("Models returned:", len(response.data))

        return ProviderDiscoveryResult(
            provider=config.provider,
            models=[
                DiscoveredModel(model=model.id)
                for model in response.data
            ],
        )