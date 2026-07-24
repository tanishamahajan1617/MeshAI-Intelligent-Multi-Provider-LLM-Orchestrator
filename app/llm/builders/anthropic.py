from langchain_anthropic import ChatAnthropic

from app.common.logging import config
from app.llm.builders.base import BaseLLMBuilder
from app.llm.types import LLMConfig


class AnthropicBuilder(BaseLLMBuilder):

    def build(
        self,
        config: LLMConfig,
    ) -> ChatAnthropic:

        kwargs = {
            "model": config.model,
            "api_key": config.api_key,
        }

        if config.temperature is not None:
            kwargs["temperature"] = config.temperature

        if config.max_tokens is not None:
            kwargs["max_tokens"] = config.max_tokens

        return ChatAnthropic(**kwargs)
    



    """class AnthropicBuilder(BaseLLMBuilder):

    def build(
        self,
        config: LLMConfig,
    ) -> ChatAnthropic:

        kwargs = {
            "model": config.model,
            "api_key": config.api_key,
        }

        if config.temperature is not None:
            kwargs["temperature"] = config.temperature

        if config.max_tokens is not None:
            kwargs["max_tokens"] = config.max_tokens

        return ChatAnthropic(**kwargs)"""