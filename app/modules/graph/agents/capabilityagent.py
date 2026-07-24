from app.modules.graph.state import GatewayState
from app.modules.graph.agents.base import BaseAgent

from app.modules.provider_management.repositories import userAPIkey_repository 
from app.llm.discovery.service import ModelDiscoveryService


class CapabilityAgent(BaseAgent):

    def __init__(
        self,
        api_key_repository:userAPIkey_repository ,
        discovery_service: ModelDiscoveryService,
    ) -> None:
        self._api_key_repository = api_key_repository
        self._discovery_service = discovery_service

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:
        api_keys = await self._api_key_repository.list_active_keys(
            user_id=state["user_id"],
        )

        discovered_models = await self._discovery_service.discover(
            api_keys=api_keys,
        )

        return {
            **state,
            "discovered_models": discovered_models,
        }