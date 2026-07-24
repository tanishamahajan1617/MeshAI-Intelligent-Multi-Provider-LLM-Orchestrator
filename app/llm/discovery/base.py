from __future__ import annotations

from abc import ABC, abstractmethod

from app.llm.schema.discovery import ProviderDiscoveryResult
from app.llm.discovery.config import DiscoveryConfig


class BaseModelDiscovery(ABC):
    """
    Base interface for all provider model discovery implementations.
    """

    @abstractmethod
    async def discover(
        self,
        config: DiscoveryConfig,
    ) -> ProviderDiscoveryResult:
        """
        Discover all models available for a provider.
        """
        ...