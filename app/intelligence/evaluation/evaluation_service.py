from __future__ import annotations

from app.intelligence.evaluation.schema import EvaluationResult
from app.intelligence.intent.schema import IntentAnalysis


class EvaluationService:
    """
    Performs lightweight validation of an LLM response before it is
    persisted or returned to the user.

    This implementation is intentionally rule-based.
    """

    async def evaluate(
        self,
        query: str,
        response: str,
        intent: IntentAnalysis,
    ) -> EvaluationResult:

        text = response.strip()

        # ---------------------------------------------------------
        # Empty response
        # ---------------------------------------------------------
        if not text:
            return EvaluationResult(
                accepted=False,
                retry=True,
                confidence=1.0,
                score=0.0,
                feedback="Model returned an empty response.",
            )

        # ---------------------------------------------------------
        # Too short
        # ---------------------------------------------------------
        if len(text) < 15:
            return EvaluationResult(
                accepted=False,
                retry=True,
                confidence=0.95,
                score=2.0,
                feedback="Response is too short.",
            )

        # ---------------------------------------------------------
        # Provider/API failure messages
        # ---------------------------------------------------------
        error_keywords = (
            "rate limit",
            "api key",
            "authentication",
            "unauthorized",
            "quota exceeded",
            "internal server error",
            "timed out",
            "connection error",
            "service unavailable",
            "bad request",
        )

        lower = text.lower()

        if any(keyword in lower for keyword in error_keywords):
            return EvaluationResult(
                accepted=False,
                retry=True,
                confidence=0.95,
                score=1.0,
                feedback="Provider returned an error response.",
            )

        # ---------------------------------------------------------
        # Broken markdown code block
        # ---------------------------------------------------------
        if text.count("```") % 2 != 0:
            return EvaluationResult(
                accepted=False,
                retry=True,
                confidence=0.90,
                score=4.0,
                feedback="Malformed markdown code block.",
            )

        # ---------------------------------------------------------
        # Generic refusal / useless answer
        # ---------------------------------------------------------
        bad_phrases = (
            "i don't know",
            "i cannot answer",
            "i'm unable to",
            "i cannot help",
        )

        if any(phrase in lower for phrase in bad_phrases):
            return EvaluationResult(
                accepted=False,
                retry=True,
                confidence=0.80,
                score=3.0,
                feedback="Response is not useful.",
            )

        # ---------------------------------------------------------
        # Passed
        # ---------------------------------------------------------
        return EvaluationResult(
            accepted=True,
            retry=False,
            confidence=0.95,
            score=9.5,
            feedback="Response passed validation.",
        )