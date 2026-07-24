from google import genai

from app.llm.discovery.base import BaseModelDiscovery as BaseDiscoveryProvider
from app.llm.discovery.config import (
    DiscoveryConfig,
    
)
from app.llm.schema.discovery import ProviderDiscoveryResult 

from app.llm.schema.discovery import DiscoveredModel

class GoogleDiscovery(BaseDiscoveryProvider):

    async def discover(
        self,
        config: DiscoveryConfig,
    ) -> ProviderDiscoveryResult:

        client = genai.Client(api_key=config.api_key)

        models = client.models.list()

        discovered = [
            DiscoveredModel(model=model.name)
            for model in models
        ]

        return ProviderDiscoveryResult(
            provider=config.provider,
            models=discovered,
        )