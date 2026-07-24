from functools import lru_cache

from app.intelligence.llm.dependencies import get_internal_llm
from app.intelligence.ranking.service import RankingEngineService


@lru_cache
def get_ranking_engine_service() -> RankingEngineService:
    return RankingEngineService(
        llm=get_internal_llm(),
    )