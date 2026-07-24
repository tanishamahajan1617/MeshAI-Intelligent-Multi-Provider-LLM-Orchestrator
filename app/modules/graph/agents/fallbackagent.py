from __future__ import annotations

from app.modules.graph.agents.base import BaseAgent
from app.modules.graph.state import GatewayState


class FallbackAgent(BaseAgent):
    """
    Handles provider/model fallback after a failed execution.

    Responsibilities:
    - Mark current provider as failed
    - Increase retry count
    - Select next routing candidate
    """

    async def run(
        self,
        state: GatewayState,
    ) -> GatewayState:

        failed_providers = list(state.get("failed_providers", []))
        retry_count = state.get("retry_count", 0)

        current = state.get("routing")

        if current is not None:
            failed_providers.append(
                f"{current.provider}:{current.model}"
            )

        queue = list(state.get("candidate_queue", []))

        if not queue:
            return {
                **state,
                "failed_providers": failed_providers,
                "retry_count": retry_count + 1,
                "routing": None,
            }

        next_candidate = queue.pop(0)

        return {
            **state,
            "failed_providers": failed_providers,
            "retry_count": retry_count + 1,
            "routing": next_candidate,
            "candidate_queue": queue,
            "response": None,
            "last_error": None,
        }