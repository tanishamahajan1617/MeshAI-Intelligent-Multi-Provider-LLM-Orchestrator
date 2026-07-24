from __future__ import annotations
from app.llm.discovery.google import GoogleDiscovery
from app.common.exceptions.providers import UnsupportedProviderError
from app.llm.discovery.base import BaseModelDiscovery
from app.llm.discovery.groq import GroqDiscovery
from app.llm.types import Provider


class DiscoveryRegistry:
    """
    Registry for provider-specific model discovery implementations.
    """

    def __init__(self) -> None:
        self._discoveries: dict[Provider, BaseModelDiscovery] = {
            Provider.GROQ: GroqDiscovery(),
            Provider.GOOGLE: GoogleDiscovery(),
        }

    def get(
        self,
        provider: Provider,
    ) -> BaseModelDiscovery:
        """
        Return the discovery implementation for the given provider.
        """

        try:
            return self._discoveries[provider]
        except KeyError as exc:
            raise UnsupportedProviderError(
                f"No discovery implementation registered for provider '{provider.value}'."
            ) from exc

    def register(
        self,
        provider: Provider,
        discovery: BaseModelDiscovery,
    ) -> None:
        """
        Register a discovery implementation for a provider.
        """

        self._discoveries[provider] = discovery


discovery_registry = DiscoveryRegistry()