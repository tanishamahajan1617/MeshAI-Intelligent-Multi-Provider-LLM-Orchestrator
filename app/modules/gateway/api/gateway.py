from fastapi import APIRouter, Depends, status

from app.modules.auth.dependencies import get_current_user
from app.modules.gateway.dependencies import get_gateway_service
from app.modules.gateway.schemas import ChatRequest, ChatResponse
from app.modules.gateway.services import GatewayService
from app.modules.identity.models import User


router = APIRouter(
    prefix="/chat",
    tags=["Gateway"],
)


@router.post(
    "/",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
    service: GatewayService = Depends(
        get_gateway_service,
    ),
    current_user: User = Depends(get_current_user),
):
    return await service.chat(
        user_id=current_user.id,
        request=request,
    )