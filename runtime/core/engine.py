"""Reference runtime wrapper around the Runtime Kernel."""

from __future__ import annotations

from typing import Iterable

from runtime.core.components import DefaultExecutionEngine, DefaultPlanner, DefaultReviewEngine, SimpleMemory
from runtime.interfaces import ICapability, IContextProvider, IExecutionEngine, IMemory, IPlanner, IReviewEngine, ISkill
from runtime.kernel import KernelResolver, RuntimeKernel, RuntimeRegistry
from runtime.models import Completion, Goal


class ReferenceRuntime:
    """Small framework-independent implementation of the canonical lifecycle."""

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
        self.kernel = RuntimeKernel(
            registry=registry,
            resolver=KernelResolver(context_budget=context_budget),
        )

    def run(self, goal: Goal) -> Completion:
        """Execute the canonical lifecycle for a goal."""

        return self.kernel.run(goal)
