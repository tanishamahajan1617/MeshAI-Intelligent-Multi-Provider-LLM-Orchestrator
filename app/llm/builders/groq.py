from langchain_groq import ChatGroq

from app.llm.builders.base import BaseLLMBuilder
from app.llm.types import LLMConfig


class GroqBuilder(BaseLLMBuilder):

    def build(
        self,
        config: LLMConfig,
    ) -> ChatGroq:

        kwargs = {
            "model": config.model,
            "api_key": config.api_key,
        }

        if config.temperature is not None:
            kwargs["temperature"] = config.temperature

        if config.max_tokens is not None:
            kwargs["max_tokens"] = config.max_tokens

        return ChatGroq(**kwargs)
    
        return ChatGroq(**kwargs)