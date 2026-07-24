from __future__ import annotations

from dataclasses import dataclass

from app.llm.types import Provider


@dataclass(frozen=True, slots=True)
class DiscoveryConfig:
    """
    Configuration required to discover models
    from a provider.
    """

    provider: Provider
    api_key: str