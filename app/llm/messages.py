from __future__ import annotations

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    SystemMessage,
)

from app.modules.conversation.domain.enums import MessageRole
from app.modules.conversation.models import Message


def to_langchain_messages(
    history: list[Message],
) -> list[BaseMessage]:
    """
    Convert conversation history into LangChain messages.
    """

    messages: list[BaseMessage] = []

    for message in history:
        if message.role == MessageRole.USER:
            messages.append(
                HumanMessage(content=message.content)
            )

        elif message.role == MessageRole.ASSISTANT:
            messages.append(
                AIMessage(content=message.content)
            )

        elif message.role == MessageRole.SYSTEM:
            messages.append(
                SystemMessage(content=message.content)
            )

    return messages