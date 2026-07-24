from __future__ import annotations

from pydantic import BaseModel, Field


class EvaluationResult(BaseModel):
    accepted: bool = Field(
        description="Whether the response satisfies quality requirements."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )

    score: float = Field(
        ge=0.0,
        le=10.0,
    )

    feedback: str = Field(
        description="Reason for the evaluation."
    )

    retry: bool = Field(
        description="Whether another model should be tried."
    )