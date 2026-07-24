from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ChatResponse(BaseModel):
    conversation_id: UUID

    message_id: UUID

    role: str = "assistant"

    content: str

    provider: str

    model: str

    created_at: datetime