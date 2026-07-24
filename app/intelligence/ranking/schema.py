from __future__ import annotations

from pydantic import BaseModel, Field

from app.llm.types import Provider


class RankingDecision(BaseModel):
    """
    Represents the final routing decision made by the ranking engine.
    """

    provider: Provider = Field(
        description="Selected provider."
    )

    model: str = Field(
        description="Selected model."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score."
    )

    reason: str = Field(
        description="Reason for selecting the model."
    )