from __future__ import annotations

import json

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate

from app.intelligence.candidate.schema import CandidateList
from app.intelligence.intent.schema import IntentAnalysis
from app.intelligence.ranking.prompts import (
    RANKING_ENGINE_SYSTEM_PROMPT,
)
from app.intelligence.ranking.schema import RankingDecision


class RankingEngineService:
    """
    AI-powered ranking engine responsible for selecting the best model.
    """

    def __init__(
        self,
        llm: BaseChatModel,
    ) -> None:
        self._chain = (
            ChatPromptTemplate.from_messages(
                [
                    ("system", RANKING_ENGINE_SYSTEM_PROMPT),
                    (
                        "human",
                        """
User Request:
{query}

Intent Analysis:
{intent}

Candidate Models:
{candidates}
                        """,
                    ),
                ]
            )
            | llm.with_structured_output(RankingDecision)
        )

    async def rank(
        self,
        query: str,
        intent: IntentAnalysis,
        candidates: CandidateList,
    ) -> RankingDecision:
        return await self._chain.ainvoke(
            {
                "query": query,
                "intent": intent.model_dump_json(indent=2),
                "candidates": json.dumps(
                    candidates.model_dump(),
                    indent=2,
                ),
            }
        )