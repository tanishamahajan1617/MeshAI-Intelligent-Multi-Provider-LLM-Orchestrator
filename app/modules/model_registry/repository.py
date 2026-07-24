from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.llm.types import Provider
from app.modules.model_registry.models import ModelRegistry


class ModelRegistryRepository:
    """Repository for Model Registry database operations."""

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_by_provider_and_model(
        self,
        provider: Provider,
        model_id: str,
    ) -> ModelRegistry | None:
        stmt = select(ModelRegistry).where(
            ModelRegistry.provider == provider,
            ModelRegistry.model_id == model_id,
        )

        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def list_by_provider(
        self,
        provider: Provider,
    ) -> list[ModelRegistry]:
        stmt = (
            select(ModelRegistry)
            .where(ModelRegistry.provider == provider)
            .order_by(ModelRegistry.model_id)
        )

        result = await self._session.execute(stmt)
        return list(result.scalars().all())

    async def list_all(self) -> list[ModelRegistry]:
        stmt = select(ModelRegistry).order_by(
            ModelRegistry.provider,
            ModelRegistry.model_id,
        )

        result = await self._session.execute(stmt)
        return list(result.scalars().all())

    async def create(
        self,
        model: ModelRegistry,
    ) -> ModelRegistry:
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return model

    async def update(
        self,
        model: ModelRegistry,
    ) -> ModelRegistry:
        await self._session.flush()
        await self._session.refresh(model)
        return model