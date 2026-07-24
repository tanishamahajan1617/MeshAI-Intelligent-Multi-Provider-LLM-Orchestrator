from __future__ import annotations

from dataclasses import dataclass

from app.llm.builders import (
   # AnthropicBuilder,
    GoogleBuilder,
    GroqBuilder,
    OpenAIBuilder,
)
from app.llm.builders.base import BaseLLMBuilder
from app.llm.types import Provider


@dataclass(frozen=True, slots=True)
class ProviderMetadata:
    """
    Metadata describing an LLM provider.
    """

    name: str
    builder: BaseLLMBuilder

    supports_streaming: bool = True
    supports_tools: bool = False
    supports_vision: bool = False


PROVIDER_REGISTRY: dict[Provider, ProviderMetadata] = {
    "openai": ProviderMetadata(
        name="OpenAI",
        builder=OpenAIBuilder(),
        supports_streaming=True,
        supports_tools=True,
        supports_vision=True,
    ),
    "google": ProviderMetadata(
        name="Google",
        builder=GoogleBuilder(),
        supports_streaming=True,
        supports_tools=True,
        supports_vision=True,
    ),
  #  "anthropic": ProviderMetadata(
   #     name="Anthropic",
    #    builder=AnthropicBuilder(),
     #   supports_streaming=True,
      #  supports_tools=True,
       # supports_vision=False,
    #),
    "groq": ProviderMetadata(
        name="Groq",
        builder=GroqBuilder(),
        supports_streaming=True,
        supports_tools=True,
        supports_vision=False,
    ),
}


def get_provider(provider: Provider) -> ProviderMetadata | None:
    """
    Return metadata for a provider.
    """
    return PROVIDER_REGISTRY.get(provider)


def get_supported_providers() -> tuple[Provider, ...]:
    """
    Return all supported providers.
    """
    return tuple(PROVIDER_REGISTRY.keys())