"""Lifecycle node functions for the LangGraph runtime.

Each node owns exactly one canonical lifecycle stage and delegates its
behavior to the Runtime Kernel components. Nodes must not reimplement
resolution, dispatch, review, or memory update logic.
"""

from __future__ import annotations

from runtime.kernel.dispatcher import KernelDispatcher
from runtime.kernel.executor import KernelExecutor
from runtime.kernel.registry import RuntimeRegistry
from runtime.kernel.resolver import KernelResolver

from runtimes.langgraph.state import LifecycleState


class LifecycleNodes:
    """Stage handlers that delegate to the Runtime Kernel components."""

    def __init__(
        self,
        registry: RuntimeRegistry,
        resolver: KernelResolver | None = None,
        dispatcher: KernelDispatcher | None = None,
        executor: KernelExecutor | None = None,
    ) -> None:
        self.registry = registry
        self.dispatcher = dispatcher or KernelDispatcher()
        self.resolver = resolver or KernelResolver(dispatcher=self.dispatcher)
        self.executor = executor or KernelExecutor(dispatcher=self.dispatcher)

    def goal(self, state: LifecycleState) -> LifecycleState:
        goal = state["goal"]
        return {"trace": state["trace"].add("goal", "goal accepted", goal_id=goal.id)}

    def capability_discovery(self, state: LifecycleState) -> LifecycleState:
        capabilities = self.resolver.discover_capabilities(
            state["goal"],
            tuple(self.registry.capabilities),
            tuple(self.registry.skills),
        )
        return {
            "capabilities": capabilities,
            "trace": state["trace"].add("capability_discovery", "capabilities discovered", count=len(capabilities)),
        }

    def skill_selection(self, state: LifecycleState) -> LifecycleState:
        selected_skills = self.resolver.select_skills(
            state["goal"],
            tuple(self.registry.skills),
            state["capabilities"],
        )
        return {
            "selected_skills": selected_skills,
            "trace": state["trace"].add("skill_selection", "skills selected", count=len(selected_skills)),
        }

    def provider_resolution(self, state: LifecycleState) -> LifecycleState:
        provider_items = self.resolver.resolve_providers(
            state["goal"],
            tuple(self.registry.providers),
            state["selected_skills"],
        )
        return {
            "provider_items": provider_items,
            "trace": state["trace"].add("provider_resolution", "providers resolved", items=len(provider_items)),
        }

    def context_assembly(self, state: LifecycleState) -> LifecycleState:
        memory = self.registry.memory
        assert memory is not None
        memory_records = self.resolver.retrieve_memory(memory, state["goal"])
        context = self.resolver.assemble_context(
            state["goal"],
            state["selected_skills"],
            state["provider_items"],
            memory_records,
        )
        return {
            "memory_records": memory_records,
            "context": context,
            "trace": state["trace"].add("context_assembly", "context assembled", context_id=context.id, items=len(context.items)),
        }

    def planning(self, state: LifecycleState) -> LifecycleState:
        planner = self.registry.planner
        assert planner is not None
        plan = self.dispatcher.plan(
            planner,
            state["goal"],
            state["context"],
            state["capabilities"],
            state["selected_skills"],
        )
        return {
            "plan": plan,
            "trace": state["trace"].add("planning", "plan created", plan_id=plan.id, steps=len(plan.steps)),
        }

    def execution_dispatch(self, state: LifecycleState) -> LifecycleState:
        execution_engine = self.registry.execution_engine
        assert execution_engine is not None
        execution = self.executor.dispatch_execution(
            execution_engine,
            state["goal"],
            state["context"],
            state["plan"],
            state["selected_skills"],
        )
        return {
            "execution": execution,
            "trace": state["trace"].add("execution_dispatch", "execution dispatched", status=execution.status),
        }

    def artifact_collection(self, state: LifecycleState) -> LifecycleState:
        artifacts = self.executor.collect_artifacts(state["execution"])
        return {
            "artifacts": artifacts,
            "trace": state["trace"].add("artifact_collection", "artifacts collected", count=len(artifacts)),
        }

    def review(self, state: LifecycleState) -> LifecycleState:
        review_engine = self.registry.review_engine
        assert review_engine is not None
        review = self.executor.review(
            review_engine,
            state["goal"],
            state["context"],
            state["plan"],
            state["execution"],
        )
        return {
            "review": review,
            "trace": state["trace"].add("review", "review completed", status=review.status, findings=len(review.findings)),
        }

    def memory_update(self, state: LifecycleState) -> LifecycleState:
        memory = self.registry.memory
        assert memory is not None
        memory_updates = self.executor.update_memory(
            memory,
            state["goal"],
            state["review"],
            state["artifacts"],
        )
        return {
            "memory_updates": memory_updates,
            "trace": state["trace"].add("memory_update", "memory update completed", updates=len(memory_updates)),
        }

    def completion(self, state: LifecycleState) -> LifecycleState:
        status = "completed" if state["review"].status == "accepted" else "review_required"
        return {
            "status": status,
            "trace": state["trace"].add("completion", "lifecycle completed", status=status),
        }
