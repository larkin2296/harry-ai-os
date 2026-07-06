"""LangGraph runtime entry point."""

from __future__ import annotations

from typing import Iterable

from runtime.core.components import DefaultExecutionEngine, DefaultPlanner, DefaultReviewEngine, SimpleMemory
from runtime.interfaces import ICapability, IContextProvider, IExecutionEngine, IMemory, IPlanner, IReviewEngine, ISkill
from runtime.kernel import KernelResolver, RuntimeRegistry
from runtime.models import Completion, Goal, RuntimeTrace
from runtime.validation import validate_goal

from runtimes.langgraph.graph import build_lifecycle_graph
from runtimes.langgraph.nodes import LifecycleNodes


class LangGraphRuntime:
    """Graph-backed implementation of the canonical lifecycle.

    Orchestration runs on LangGraph; stage behavior is delegated to the
    Runtime Kernel components. The constructor mirrors ``ReferenceRuntime``
    so the two runtimes are interchangeable for the same components.
    """

    def __init__(
        self,
        capabilities: Iterable[ICapability] = (),
        skills: Iterable[ISkill] = (),
        providers: Iterable[IContextProvider] = (),
        memory: IMemory | None = None,
        planner: IPlanner | None = None,
        execution_engine: IExecutionEngine | None = None,
        review_engine: IReviewEngine | None = None,
        context_budget: int | None = None,
    ) -> None:
        registry = RuntimeRegistry()
        for capability in capabilities:
            registry.register_capability(capability)
        for skill in skills:
            registry.register_skill(skill)
        for provider in providers:
            registry.register_provider(provider)

        registry.set_memory(memory or SimpleMemory())
        registry.set_planner(planner or DefaultPlanner())
        registry.set_execution_engine(execution_engine or DefaultExecutionEngine())
        registry.set_review_engine(review_engine or DefaultReviewEngine())

        self.registry = registry
        self.nodes = LifecycleNodes(
            registry=registry,
            resolver=KernelResolver(context_budget=context_budget),
        )
        self.graph = build_lifecycle_graph(self.nodes)

    def run(self, goal: Goal) -> Completion:
        """Execute the canonical lifecycle for a goal through the graph."""

        validate_goal(goal)
        self.registry.require_ready()

        final_state = self.graph.invoke({"goal": goal, "trace": RuntimeTrace()})

        return Completion(
            status=final_state["status"],
            goal=goal,
            context=final_state["context"],
            plan=final_state["plan"],
            artifacts=final_state["artifacts"],
            review=final_state["review"],
            memory_updates=final_state["memory_updates"],
            trace=final_state["trace"],
        )
