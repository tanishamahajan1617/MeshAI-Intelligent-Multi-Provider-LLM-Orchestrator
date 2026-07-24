from __future__ import annotations

from pydantic import BaseModel

from app.llm.types import Provider


class CandidateModel(BaseModel):
    """
    Represents a model that can be considered by the ranking engine.
    """

    provider: Provider
    model: str


class CandidateList(BaseModel):
    """
    Collection of candidate models.
    """

    candidates: list[CandidateModel]