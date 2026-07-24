from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.modules.model_registry.repository import ModelRegistryRepository
from app.modules.model_registry.service import ModelRegistryService


def get_model_registry_service(
    session: AsyncSession = Depends(get_db),
) -> ModelRegistryService:

    repository = ModelRegistryRepository(session)

    return ModelRegistryService(repository)