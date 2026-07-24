from uuid import UUID
from pydantic import BaseModel

class ChatRequest(BaseModel):
    conversation_id: UUID | None = None

    message: str



    temperature: float | None = None
    max_tokens: int | None = None