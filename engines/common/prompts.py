"""Provider-neutral prompt builders for LLM engine components."""

from __future__ import annotations

from typing import Iterable

from runtime.interfaces import ISkill
from runtime.models import Capability, Context, ExecutionResult, Goal, Plan


JSON_ONLY = "Return only valid JSON matching the requested structure. Do not include explanations or markdown."


def build_planner_prompt(
    goal: Goal,
    context: Context,
    capabilities: Iterable[Capability],
    skills: Iterable[ISkill],
) -> tuple[str, str]:
    system = "You are a planner component in Harry AI OS. " + JSON_ONLY
    user = "\n".join(
        (
            "Build a concise plan for the goal.",
            "",
            _goal_block(goal),
            _context_block(context),
            _capability_block(capabilities),
            _skill_block(skills),
            "",
            'Required JSON shape: {"steps": ["..."], "review_checkpoints": ["..."], "uncertainty": ["..."], "stop_conditions": ["..."]}',
        )
    )
    return system, user


def build_execution_prompt(
    goal: Goal,
    context: Context,
    plan: Plan,
    skills: Iterable[ISkill],
) -> tuple[str, str]:
    system = "You are an execution component in Harry AI OS. " + JSON_ONLY
    user = "\n".join(
        (
            "Produce one reviewable artifact for the accepted plan.",
            "",
            _goal_block(goal),
            _context_block(context),
            _plan_block(plan),
            _skill_block(skills),
            "",
            'Required JSON shape: {"title": "...", "content": "...", "notes": ["..."]}',
        )
    )
    return system, user


def build_review_prompt(
    goal: Goal,
    context: Context,
    plan: Plan,
    result: ExecutionResult,
) -> tuple[str, str]:
    system = "You are a review component in Harry AI OS. " + JSON_ONLY
    user = "\n".join(
        (
            "Review the execution result against the goal, constraints, plan, and context.",
            "",
            _goal_block(goal),
            _context_block(context),
            _plan_block(plan),
            _execution_block(result),
            "",
            'Required JSON shape: {"status": "accepted" | "changes_requested", "findings": ["..."], "memory_candidates": ["..."]}',
        )
    )
    return system, user


def _goal_block(goal: Goal) -> str:
    return "\n".join(
        (
            "Goal:",
            f"- id: {goal.id}",
            f"- objective: {goal.objective}",
            f"- constraints: {_format_list(goal.constraints)}",
            f"- expected_outcome: {goal.expected_outcome}",
        )
    )


def _context_block(context: Context) -> str:
    lines = ["Context:", f"- id: {context.id}", f"- decision_record: {_format_list(context.decision_record)}", "- items:"]
    for item in context.items:
        lines.append(f"  - [{item.kind}] {item.content} (source={item.source})")
    return "\n".join(lines)


def _capability_block(capabilities: Iterable[Capability]) -> str:
    lines = ["Capabilities:"]
    for capability in capabilities:
        lines.append(f"- {capability.id}: {capability.name} - {capability.description}")
    return "\n".join(lines)


def _skill_block(skills: Iterable[ISkill]) -> str:
    lines = ["Skills:"]
    for skill in skills:
        capability = skill.capability()
        lines.append(f"- {capability.id}: {capability.name} - {skill.guidance()}")
    return "\n".join(lines)


def _plan_block(plan: Plan) -> str:
    return "\n".join(
        (
            "Plan:",
            f"- id: {plan.id}",
            f"- steps: {_format_list(plan.steps)}",
            f"- review_checkpoints: {_format_list(plan.review_checkpoints)}",
            f"- uncertainty: {_format_list(plan.uncertainty)}",
            f"- stop_conditions: {_format_list(plan.stop_conditions)}",
        )
    )


def _execution_block(result: ExecutionResult) -> str:
    lines = ["Execution Result:", f"- status: {result.status}", f"- notes: {_format_list(result.notes)}", "- artifacts:"]
    for artifact in result.artifacts:
        lines.append(f"  - {artifact.title}: {artifact.content}")
    return "\n".join(lines)


def _format_list(values: Iterable[str]) -> str:
    items = tuple(values)
    return ", ".join(items) if items else "(none)"

