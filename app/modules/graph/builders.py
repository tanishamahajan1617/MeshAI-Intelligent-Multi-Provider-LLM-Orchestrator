from langgraph.graph import START, END, StateGraph
from app.modules.graph.dependencies import GraphDependencies
from app.modules.graph.state import GatewayState
from app.modules.graph.agents.intent import IntentAgent
from app.modules.graph.agents.capabilityagent import CapabilityAgent
from app.modules.graph.agents.persistenceagent import PersistenceAgent
from app.modules.graph.agents.executionagent import ExecutionAgent
from app.modules.graph.agents.providerselectionagent import ProviderSelectionAgent
from typing import Literal

from app.modules.graph.state import GatewayState


class GatewayGraphBuilder:

    def __init__(
        self,
        deps: GraphDependencies,
    ) -> None:

        self._deps = deps

    def build(self):

        workflow = StateGraph(GatewayState)

        intent_agent = IntentAgent(
            self._deps.intent_service,
        )

        capability_agent = CapabilityAgent(
            self._deps.api_key_repository,
            self._deps.discovery_service,
        )

        provider_selection_agent = ProviderSelectionAgent(
            self._deps.candidate_service,
            self._deps.ranking_service,
            self._deps.key_selection_service,
        )

        execution_agent = ExecutionAgent(
        conversation_service=self._deps.conversation_service,
        encryption_service=self._deps.encryption_service,
        llm_factory=self._deps.llm_factory,
    )

        persistence_agent = PersistenceAgent(
            self._deps.conversation_service,
        )

        workflow.add_node("intent", intent_agent.run)
        workflow.add_node("capability", capability_agent.run)
        workflow.add_node("provider_selection", provider_selection_agent.run)
        workflow.add_node("execution", execution_agent.run)
        workflow.add_node("persistence", persistence_agent.run)

        workflow.add_edge(START, "intent")
        workflow.add_edge("intent", "capability")
        workflow.add_edge("capability", "provider_selection")
        workflow.add_edge("provider_selection", "execution")
        workflow.add_edge("execution", "persistence")
        workflow.add_edge("persistence", END)

        gateway_graph = workflow.compile()
        return gateway_graph




    def execution_router(
        state: GatewayState,
    ) -> Literal["persistence", "fallback", "__end__"]:

        # Successful execution
        if state["response"] is not None:
            return "persistence"

        # Retry limit reached
        if state["retry_count"] >= 3:
            return "__end__"

        # Retry using fallback
        return "fallback"