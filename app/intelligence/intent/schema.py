from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class TaskType(str, Enum):
    CHAT = "chat"
    QUESTION_ANSWERING = "question_answering"
    SUMMARIZATION = "summarization"
    TRANSLATION = "translation"

    CODE_GENERATION = "code_generation"
    CODE_REVIEW = "code_review"
    DEBUGGING = "debugging"

    REASONING = "reasoning"
    DATA_ANALYSIS = "data_analysis"

    CREATIVE_WRITING = "creative_writing"

    UNKNOWN = "unknown"


class Complexity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class IntentAnalysis(BaseModel):
    """
    Structured representation of the user's request.
    """

    task: TaskType = Field(
        description="Primary task identified from the user's request."
    )

    complexity: Complexity = Field(
        description="Estimated complexity of the request."
    )

    requires_reasoning: bool = Field(
        description="Whether the request requires multi-step reasoning."
    )

    requires_code: bool = Field(
        description="Whether the request involves programming."
    )

    requires_vision: bool = Field(
        description="Whether image understanding is required."
    )

    requires_tool_calling: bool = Field(
        description="Whether external tools are likely required."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score for the intent analysis."
    )