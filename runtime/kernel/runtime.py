"""Runtime Kernel orchestration."""

from __future__ import annotations

from runtime.kernel.dispatcher import KernelDispatcher
from runtime.kernel.executor import KernelExecutor
from runtime.kernel.registry import RuntimeRegistry
from runtime.kernel.resolver import KernelResolver
from runtime.models import Completion, Goal, RuntimeTrace
from runtime.validation import validate_goal


class RuntimeKernel:
    """Canonical execution core shared by runtime implementations."""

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

    def run(self, goal: Goal) -> Completion:
        """Run the canonical kernel lifecycle."""

        validate_goal(goal)
        self.registry.require_ready()

        memory = self.registry.memory
        planner = self.registry.planner
        execution_engine = self.registry.execution_engine
        review_engine = self.registry.review_engine
        assert memory is not None
        assert planner is not None
        assert execution_engine is not None
        assert review_engine is not None

        trace = RuntimeTrace().add("goal", "goal accepted", goal_id=goal.id)

        capabilities = self.resolver.discover_capabilities(
            goal,
            tuple(self.registry.capabilities),
            tuple(self.registry.skills),
        )
        trace = trace.add("capability_discovery", "capabilities discovered", count=len(capabilities))

        selected_skills = self.resolver.select_skills(goal, tuple(self.registry.skills), capabilities)
        trace = trace.add("skill_selection", "skills selected", count=len(selected_skills))

        provider_items = self.resolver.resolve_providers(goal, tuple(self.registry.providers), selected_skills)
        trace = trace.add("provider_resolution", "providers resolved", items=len(provider_items))

        memory_records = self.resolver.retrieve_memory(memory, goal)
        context = self.resolver.assemble_context(goal, selected_skills, provider_items, memory_records)
        trace = trace.add("context_assembly", "context assembled", context_id=context.id, items=len(context.items))

        plan = self.dispatcher.plan(planner, goal, context, capabilities, selected_skills)
        trace = trace.add("planning", "plan created", plan_id=plan.id, steps=len(plan.steps))

        execution = self.executor.dispatch_execution(execution_engine, goal, context, plan, selected_skills)
        trace = trace.add("execution_dispatch", "execution dispatched", status=execution.status)

        artifacts = self.executor.collect_artifacts(execution)
        trace = trace.add("artifact_collection", "artifacts collected", count=len(artifacts))

        review = self.executor.review(review_engine, goal, context, plan, execution)
        trace = trace.add("review", "review completed", status=review.status, findings=len(review.findings))

        memory_updates = self.executor.update_memory(memory, goal, review, artifacts)
        trace = trace.add("memory_update", "memory update completed", updates=len(memory_updates))

        completion_status = "completed" if review.status == "accepted" else "review_required"
        trace = trace.add("completion", "lifecycle completed", status=completion_status)

        return Completion(
            status=completion_status,
            goal=goal,
            context=context,
            plan=plan,
            artifacts=artifacts,
            review=review,
            memory_updates=memory_updates,
            trace=trace,
        )

