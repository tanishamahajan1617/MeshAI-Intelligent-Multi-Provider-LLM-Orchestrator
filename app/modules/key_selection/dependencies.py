from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db

from app.modules.provider_management.dependencies import get_provider_service
from app.modules.provider_management.repositories.userAPIkey_repository import UserAPIKeyRepository
from app.modules.key_selection.services.key_selection_service import KeySelectionService


def get_key_selection_service(
    db: AsyncSession = Depends(get_db),
    provider_service = Depends(get_provider_service),
) -> KeySelectionService:
    repository = UserAPIKeyRepository(db)

    return KeySelectionService(
        provider_service=provider_service,
        repository=repository,
    )