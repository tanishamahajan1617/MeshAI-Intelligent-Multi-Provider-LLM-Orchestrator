from __future__ import annotations

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate

from app.intelligence.intent.prompts import (
    INTENT_ANALYZER_SYSTEM_PROMPT,
)
from app.intelligence.intent.schema import IntentAnalysis
import json

class IntentAnalyzerService:
    """
    Service responsible for analyzing a user's request and producing
    a structured intent analysis.
    """

    def __init__(
        self,
        llm: BaseChatModel,
    ) -> None:
       self._chain = (
    ChatPromptTemplate.from_messages(
        [
            ("system", INTENT_ANALYZER_SYSTEM_PROMPT),
            ("human", "{query}"),
        ]
    )
    | llm
)

    async def analyze(
    self,
    query: str,
   ) -> IntentAnalysis:

            response = await self._chain.ainvoke(
                {
                    "query": query,
                }
            )

            content = response.content.strip()

            # Remove Markdown code fences
            if content.startswith("```"):
                lines = content.splitlines()

                # Remove first line (```json)
                lines = lines[1:]

                # Remove last line (```)
                if lines and lines[-1].strip() == "```":
                    lines = lines[:-1]

                content = "\n".join(lines)

            data = json.loads(content)

            return IntentAnalysis.model_validate(data)