"""Execution phase helper for the Runtime Kernel."""

from __future__ import annotations

from runtime.kernel.dispatcher import KernelDispatcher
from runtime.models import Artifact, Context, ExecutionResult, Goal, MemoryRecord, Plan, ReviewResult
from runtime.interfaces import IExecutionEngine, IMemory, IReviewEngine, ISkill


class KernelExecutor:
    """Runs dispatch, artifact collection, review, and memory update."""

    def __init__(self, dispatcher: KernelDispatcher | None = None) -> None:
        self.dispatcher = dispatcher or KernelDispatcher()

    def dispatch_execution(
        self,
        execution_engine: IExecutionEngine,
        goal: Goal,
        context: Context,
        plan: Plan,
        selected_skills: tuple[ISkill, ...],
    ) -> ExecutionResult:
        return self.dispatcher.execute(execution_engine, goal, context, plan, selected_skills)

    def collect_artifacts(self, execution: ExecutionResult) -> tuple[Artifact, ...]:
        return tuple(execution.artifacts)

    def review(
        self,
        review_engine: IReviewEngine,
        goal: Goal,
        context: Context,
        plan: Plan,
        execution: ExecutionResult,
    ) -> ReviewResult:
        return self.dispatcher.review(review_engine, goal, context, plan, execution)

    def update_memory(
        self,
        memory: IMemory,
        goal: Goal,
        review: ReviewResult,
        artifacts: tuple[Artifact, ...],
    ) -> tuple[MemoryRecord, ...]:
        return self.dispatcher.update_memory(memory, goal, review, artifacts)

