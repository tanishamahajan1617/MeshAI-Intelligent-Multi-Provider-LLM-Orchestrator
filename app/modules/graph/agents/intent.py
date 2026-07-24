from app.intelligence.intent.service import IntentAnalyzerService

from .base import BaseAgent
from app.modules.graph.state import GatewayState


class IntentAgent(BaseAgent):

    def __init__(
        self,
        intent_service: IntentAnalyzerService,
    ):
        self._intent_service = intent_service

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:

        intent = await self._intent_service.analyze(
            query=state["query"],
        )

        return {
            **state,
            "intent": intent,
        }