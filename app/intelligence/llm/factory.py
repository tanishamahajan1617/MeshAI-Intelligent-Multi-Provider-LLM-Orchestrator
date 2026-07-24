from langchain_core.language_models.chat_models import BaseChatModel

from app.llm.factory import LLMFactory

from .config import get_internal_llm_config


class InternalLLMFactory:

    def __init__(self):
        self._factory = LLMFactory()

    def create(self) -> BaseChatModel:
        config = get_internal_llm_config()
        return self._factory.create(config)