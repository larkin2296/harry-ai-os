"""Provider-neutral LLM implementations of runtime engine interfaces."""

from __future__ import annotations

from typing import Any, Iterable

from engines.common.client import ChatClient, parse_json_object
from engines.common.prompts import build_execution_prompt, build_planner_prompt, build_review_prompt
from runtime.interfaces import IExecutionEngine, IPlanner, IReviewEngine, ISkill
from runtime.models import Artifact, Capability, Context, ExecutionResult, Goal, Plan, ReviewResult


class LLMPlanner(IPlanner):
    """LLM-backed planner that depends only on ChatClient."""

    def __init__(self, client: ChatClient) -> None:
        self._client = client

    def plan(self, goal: Goal, context: Context, capabilities: Iterable[Capability], skills: Iterable[ISkill]) -> Plan:
        capability_tuple = tuple(capabilities)
        skill_tuple = tuple(skills)
        system, user = build_planner_prompt(goal, context, capability_tuple, skill_tuple)
        data = parse_json_object(self._client.complete(system, user))
        return Plan(
            goal_id=goal.id,
            steps=_string_tuple(data.get("steps")),
            selected_capability_ids=tuple(capability.id for capability in capability_tuple),
            selected_skill_ids=tuple(skill.capability().id for skill in skill_tuple),
            review_checkpoints=_string_tuple(data.get("review_checkpoints")),
            uncertainty=_string_tuple(data.get("uncertainty")),
            stop_conditions=_string_tuple(data.get("stop_conditions")),
        )


class LLMExecutionEngine(IExecutionEngine):
    """LLM-backed execution engine that produces one reviewable artifact."""

    def __init__(self, client: ChatClient) -> None:
        self._client = client

    def execute(self, goal: Goal, context: Context, plan: Plan, skills: Iterable[ISkill]) -> ExecutionResult:
        system, user = build_execution_prompt(goal, context, plan, tuple(skills))
        data = parse_json_object(self._client.complete(system, user))
        artifact = Artifact(
            title=str(data.get("title") or f"LLM execution for {goal.objective}"),
            content=str(data.get("content") or ""),
            goal_id=goal.id,
            origin="LLMExecutionEngine",
            context_id=context.id,
            metadata={"plan_id": plan.id},
        )
        return ExecutionResult(
            status="completed",
            artifacts=(artifact,),
            notes=_string_tuple(data.get("notes")),
        )


class LLMReviewEngine(IReviewEngine):
    """LLM-backed review engine."""

    def __init__(self, client: ChatClient) -> None:
        self._client = client

    def review(self, goal: Goal, context: Context, plan: Plan, result: ExecutionResult) -> ReviewResult:
        system, user = build_review_prompt(goal, context, plan, result)
        data = parse_json_object(self._client.complete(system, user))
        status = str(data.get("status") or "changes_requested")
        if status not in {"accepted", "changes_requested"}:
            status = "changes_requested"
        return ReviewResult(
            status=status,
            findings=_string_tuple(data.get("findings")),
            memory_candidates=_string_tuple(data.get("memory_candidates")),
        )


def _string_tuple(value: Any) -> tuple[str, ...]:
    if value is None:
        return tuple()
    if isinstance(value, (list, tuple)):
        return tuple(str(item) for item in value if str(item))
    if isinstance(value, str):
        return (value,) if value else tuple()
    return (str(value),)

