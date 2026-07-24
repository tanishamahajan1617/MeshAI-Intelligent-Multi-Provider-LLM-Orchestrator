from functools import lru_cache

from app.intelligence.intent.service import IntentAnalyzerService
from app.intelligence.llm.dependencies import get_internal_llm


@lru_cache
def get_intent_analyzer_service() -> IntentAnalyzerService:
    return IntentAnalyzerService(
        llm=get_internal_llm(),
    )