from __future__ import annotations

from uuid import UUID

from app.modules.provider_management.models import UserAPIKey
from app.modules.provider_management.services import ProviderService
from app.modules.provider_management.repositories import (
    UserAPIKeyRepository,
)

from ..exceptions import (
    NoActiveAPIKeyException,
    ProviderKeyNotFoundException,
)


class KeySelectionService:
    """
    Selects the most appropriate API key for a chat request.

    Current strategy:
    - If provider is None:
        return the user's highest priority active key.
    - If provider is specified:
        return the user's highest priority active key
        for that provider.

    Future versions may include:
    - health score
    - rate limit awareness
    - latency
    - cost optimization
    - automatic failover
    """

    def __init__(
        self,
        provider_service: ProviderService,
        repository: UserAPIKeyRepository,
    ) -> None:
        self._provider_service = provider_service
        self._repository = repository

    async def select_key(
        self,
        user_id: UUID,
        provider: str | None,
    ) -> UserAPIKey:

        if provider is None:
            return await self._select_default_key(user_id)

        return await self._select_provider_key(
            user_id=user_id,
            provider=provider,
        )

    async def _select_default_key(
        self,
        user_id: UUID,
    ) -> UserAPIKey:

        keys = await self._repository.list_active_keys(
            user_id
        )

        if not keys:
            raise NoActiveAPIKeyException()

        return keys[0]

    async def _select_provider_key(
        self,
        user_id: UUID,
        provider: str,
    ) -> UserAPIKey:

        provider_obj = (
            await self._provider_service.get_provider_by_name(
                provider
            )
        )

        key = await self._repository.get_best_key(
            user_id=user_id,
            provider_id=provider_obj.id,
        )

        if key is None:
            raise ProviderKeyNotFoundException(
                provider
            )

        return key