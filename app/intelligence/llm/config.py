
from app.core.settings import settings
from app.llm.types import LLMConfig, Provider


def get_internal_llm_config() -> LLMConfig:
    return LLMConfig(
        provider=Provider(settings.INTERNAL_PROVIDER.lower()),
        model=settings.INTERNAL_MODEL,
        api_key=settings.INTERNAL_GROQ_API_KEY,
        temperature=0,
        max_tokens=None,
    )