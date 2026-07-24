from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db

from app.modules.conversation.dependencies import (
    get_conversation_service,
)
from app.modules.conversation.services import (
    ConversationService,
)

from app.modules.graph.providers import (
    get_gateway_graph,
)

from .services import GatewayService


def get_gateway_service(
    db: AsyncSession = Depends(get_db),
    conversation_service: ConversationService = Depends(
        get_conversation_service,
    ),
):
    return GatewayService(
        conversation_service=conversation_service,
        gateway_graph=get_gateway_graph(db),
    )