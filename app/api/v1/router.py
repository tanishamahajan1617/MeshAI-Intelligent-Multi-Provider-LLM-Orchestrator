from fastapi import APIRouter

from app.modules.auth.api.auth import router as auth_router
from app.modules.auth.api.oauth import router as oauth_router
from app.modules.identity.api import router as identity_router
from app.modules.provider_management.api.provider_router import (
    router as provider_management_router,
)
from app.modules.gateway.api import router as gateway_router
from app.modules.provider_management.api.user_api_key import (
    router as user_api_key_router,
)
from app.modules.conversation.api.conversation_router import (
    router as conversation_router,
)

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth_router)
api_router.include_router(oauth_router)
api_router.include_router(identity_router)
api_router.include_router(user_api_key_router)
api_router.include_router(gateway_router)
api_router.include_router(provider_management_router)
api_router.include_router(conversation_router)