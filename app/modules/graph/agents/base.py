from __future__ import annotations

from abc import ABC, abstractmethod

from app.modules.graph.dependencies import GraphDependencies
from app.modules.graph.state import GatewayState


class BaseAgent(ABC):
    """
    Base contract for every MeshAI agent.

    Every agent:
    - Reads GatewayState
    - Executes exactly one responsibility
    - Returns updated GatewayState
    """

    @abstractmethod
    async def run(
        self,
        state: GatewayState,
        deps: GraphDependencies,
    ) -> GatewayState:
        raise NotImplementedError