
from __future__ import annotations
from dataclasses import dataclass
from typing import Literal
from dataclasses import dataclass
from enum import Enum


class Provider(str, Enum):
    OPENAI = "openai"
    GOOGLE = "google"
    ANTHROPIC = "anthropic"
    GROQ = "groq"


@dataclass(frozen=True, slots=True)
class LLMConfig:
    provider: Provider
    model: str
    api_key: str

    temperature: float | None = None
    max_tokens: int | None = None

