"""Default replaceable runtime components."""

from __future__ import annotations

from typing import Iterable

from runtime.interfaces import IContextProvider, IExecutionEngine, IMemory, IPlanner, IReviewEngine, ISkill
from runtime.models import (
    Artifact,
    Capability,
    Context,
    ContextItem,
    ExecutionResult,
    Goal,
    MemoryRecord,
    Plan,
    ReviewResult,
)


def _words(value: str) -> set[str]:
    return {part.strip(".,:;!?()[]{}").lower() for part in value.split() if part.strip()}


class SimpleSkill(ISkill):
    """Minimal documented capability implementation."""

    def __init__(
        self,
        name: str,
        description: str,
        guidance: str,
        trigger_keywords: Iterable[str] = (),
        constraints: Iterable[str] = (),
        dependencies: Iterable[str] = (),
        priority: int = 0,
    ) -> None:
        self._capability = Capability(
            name=name,
            description=description,
            constraints=tuple(constraints),
            priority=priority,
            metadata={"kind": "skill", "dependencies": tuple(dependencies)},
        )
        self._guidance = guidance
        self._trigger_keywords = tuple(keyword.lower() for keyword in trigger_keywords)
        self._dependencies = tuple(dependencies)

    def capability(self) -> Capability:
        return self._capability

    def is_applicable(self, goal: Goal, context: Context | None = None) -> bool:
        if not self._trigger_keywords:
            return True
        goal_words = _words(goal.objective + " " + " ".join(goal.constraints))
        return any(keyword in goal_words for keyword in self._trigger_keywords)

    def guidance(self) -> str:
        return self._guidance

    def dependencies(self) -> tuple[str, ...]:
        return self._dependencies


class SimpleContextProvider(IContextProvider):
    """Simple static context provider for deterministic reference behavior."""

    def __init__(self, name: str, items: Iterable[str] = (), priority: int = 0) -> None:
        self.name = name
        self.items = tuple(items)
        self.priority = priority

    def provide(self, goal: Goal, selected_skills: Iterable[ISkill]) -> tuple[ContextItem, ...]:
        goal_words = _words(goal.objective)
        candidates: list[ContextItem] = []
        for item in self.items:
            item_words = _words(item)
            if not goal_words or goal_words.intersection(item_words):
                candidates.append(
                    ContextItem(
                        content=item,
                        source=self.name,
                        kind="provider",
                        priority=self.priority,
                        provenance={"provider": self.name},
                    )
                )
        return tuple(candidates)


class SimpleMemory(IMemory):
    """In-memory IMemory implementation used by the reference runtime."""

    def __init__(self, records: Iterable[MemoryRecord] = ()) -> None:
        self._records: list[MemoryRecord] = list(records)

    @property
    def records(self) -> tuple[MemoryRecord, ...]:
        return tuple(self._records)

    def retrieve(self, goal: Goal) -> tuple[MemoryRecord, ...]:
        goal_words = _words(goal.objective)
        if not goal_words:
            return tuple()

        matches = [
            record
            for record in self._records
            if record.accepted and goal_words.intersection(_words(record.content + " " + record.scope))
        ]
        return tuple(matches)

    def update(self, goal: Goal, review: ReviewResult, artifacts: Iterable[Artifact]) -> tuple[MemoryRecord, ...]:
        updates: list[MemoryRecord] = []
        for candidate in review.memory_candidates:
            record = MemoryRecord(
                content=candidate,
                scope=goal.id,
                source="review",
                provenance={"goal_id": goal.id, "review_status": review.status},
            )
            self._records.append(record)
            updates.append(record)
        return tuple(updates)


class DefaultPlanner(IPlanner):
    """Minimal planner that preserves traceable, bounded work."""

    def plan(self, goal: Goal, context: Context, capabilities: Iterable[Capability], skills: Iterable[ISkill]) -> Plan:
        capability_ids = tuple(capability.id for capability in capabilities)
        skill_ids = tuple(skill.capability().id for skill in skills)

        steps = (
            "interpret goal and constraints",
            "apply selected skills and context",
            "produce reviewable artifact",
        )
        if context.items:
            steps = steps + ("preserve context provenance",)

        return Plan(
            goal_id=goal.id,
            steps=steps,
            selected_capability_ids=capability_ids,
            selected_skill_ids=skill_ids,
            review_checkpoints=("artifact review",),
            stop_conditions=("missing required goal objective",),
        )


class DefaultExecutionEngine(IExecutionEngine):
    """Minimal execution engine that creates a deterministic artifact."""

    def execute(self, goal: Goal, context: Context, plan: Plan, skills: Iterable[ISkill]) -> ExecutionResult:
        skill_names = tuple(skill.capability().name for skill in skills)
        context_lines = tuple(f"- {item.content} ({item.source})" for item in context.items)

        content_parts = [
            f"Goal: {goal.objective}",
            "Plan:",
            *[f"- {step}" for step in plan.steps],
        ]
        if skill_names:
            content_parts.extend(["Selected skills:", *[f"- {name}" for name in skill_names]])
        if context_lines:
            content_parts.extend(["Context:", *context_lines])

        artifact = Artifact(
            title=f"Reference execution for {goal.objective}",
            content="\n".join(content_parts),
            goal_id=goal.id,
            origin="DefaultExecutionEngine",
            context_id=context.id,
            metadata={"plan_id": plan.id, "selected_skills": skill_names},
        )
        return ExecutionResult(status="completed", artifacts=(artifact,), notes=("executed default plan",))


class DefaultReviewEngine(IReviewEngine):
    """Minimal review engine for the reference runtime."""

    def review(self, goal: Goal, context: Context, plan: Plan, result: ExecutionResult) -> ReviewResult:
        findings: list[str] = []

        if not result.artifacts:
            findings.append("execution produced no artifacts")
        if not plan.steps:
            findings.append("plan has no steps")
        if goal.constraints and not context.items:
            findings.append("goal has constraints but context is empty")

        status = "accepted" if not findings and result.status == "completed" else "changes_requested"
        return ReviewResult(status=status, findings=tuple(findings))

