from langchain_core.language_models.chat_models import BaseChatModel

from app.llm.exceptions import UnsupportedProviderException
from app.llm.registry import get_provider
from app.llm.types import LLMConfig


class LLMFactory:
    """
    Factory responsible for creating provider-specific LangChain chat models.
    """

    def create(
        self,
        config: LLMConfig,
    ) -> BaseChatModel:

        metadata = get_provider(config.provider)

        if metadata is None:
            raise UnsupportedProviderException(config.provider)

        return metadata.builder.build(config)