from functools import lru_cache

from langchain_core.language_models.chat_models import BaseChatModel

from .factory import InternalLLMFactory


@lru_cache
def get_internal_llm() -> BaseChatModel:
    return InternalLLMFactory().create()