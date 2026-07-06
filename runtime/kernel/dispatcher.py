"""Dispatch boundary for runtime interfaces."""

from __future__ import annotations

from typing import Iterable

from runtime.interfaces import IContextProvider, IExecutionEngine, IMemory, IPlanner, IReviewEngine, ISkill
from runtime.models import Artifact, Capability, Context, ContextItem, ExecutionResult, Goal, MemoryRecord, Plan, ReviewResult


class KernelDispatcher:
    """Calls replaceable components through their interfaces."""

    def provide(self, provider: IContextProvider, goal: Goal, selected_skills: Iterable[ISkill]) -> tuple[ContextItem, ...]:
        return provider.provide(goal, selected_skills)

    def retrieve_memory(self, memory: IMemory, goal: Goal) -> tuple[MemoryRecord, ...]:
        return memory.retrieve(goal)

    def plan(
        self,
        planner: IPlanner,
        goal: Goal,
        context: Context,
        capabilities: Iterable[Capability],
        skills: Iterable[ISkill],
    ) -> Plan:
        return planner.plan(goal, context, capabilities, skills)

    def execute(
        self,
        execution_engine: IExecutionEngine,
        goal: Goal,
        context: Context,
        plan: Plan,
        skills: Iterable[ISkill],
    ) -> ExecutionResult:
        return execution_engine.execute(goal, context, plan, skills)

    def review(
        self,
        review_engine: IReviewEngine,
        goal: Goal,
        context: Context,
        plan: Plan,
        execution: ExecutionResult,
    ) -> ReviewResult:
        return review_engine.review(goal, context, plan, execution)

    def update_memory(
        self,
        memory: IMemory,
        goal: Goal,
        review: ReviewResult,
        artifacts: Iterable[Artifact],
    ) -> tuple[MemoryRecord, ...]:
        return memory.update(goal, review, artifacts)

