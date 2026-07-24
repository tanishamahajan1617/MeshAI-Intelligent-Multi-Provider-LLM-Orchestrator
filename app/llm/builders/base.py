from __future__ import annotations

from abc import ABC, abstractmethod

from langchain_core.language_models.chat_models import BaseChatModel

from app.llm.types import LLMConfig


class BaseLLMBuilder(ABC):
    """
    Base interface for all provider builders.
    """
    @abstractmethod
    def build(
            self,
            config: LLMConfig,
        ) -> BaseChatModel:
            """
            Build and return a configured LangChain chat model.
            """
            ...