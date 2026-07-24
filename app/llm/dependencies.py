from __future__ import annotations

from app.llm.factory import LLMFactory

_factory = LLMFactory()


def get_llm_factory() -> LLMFactory:
    """
    Returns the application LLM factory.
    """
    return _factory