"""Data models for the reference runtime.

These models are intentionally simple and standard-library only. They represent
the Foundation Specification entities closely enough for the reference runtime
without defining storage formats or external APIs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Mapping

from runtime.utils.ids import stable_id


def _now() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(frozen=True)
class Goal:
    """A user or system objective that initiates work."""

    objective: str
    constraints: tuple[str, ...] = ()
    expected_outcome: str = ""
    known_risks: tuple[str, ...] = ()
    missing_information: tuple[str, ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("goal", self.objective))


@dataclass(frozen=True)
class Capability:
    """A discoverable unit of possible behavior."""

    name: str
    description: str
    inputs: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()
    constraints: tuple[str, ...] = ()
    priority: int = 0
    metadata: Mapping[str, Any] = field(default_factory=dict)
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("capability", self.name))


@dataclass(frozen=True)
class ContextItem:
    """One candidate or included context item."""

    content: str
    source: str
    kind: str = "evidence"
    priority: int = 0
    provenance: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Context:
    """Bounded task-relevant information for one cognitive step."""

    goal_id: str
    items: tuple[ContextItem, ...] = ()
    selected_skill_ids: tuple[str, ...] = ()
    lifecycle: tuple[str, ...] = (
        "collect",
        "normalize",
        "rank",
        "filter",
        "compress",
        "inject",
    )
    budget: int | None = None
    decision_record: tuple[str, ...] = ()
    created_at: datetime = field(default_factory=_now)
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("context", self.goal_id + str(self.created_at.timestamp())))


@dataclass(frozen=True)
class Plan:
    """Ordered work produced by a planner."""

    goal_id: str
    steps: tuple[str, ...]
    selected_capability_ids: tuple[str, ...] = ()
    selected_skill_ids: tuple[str, ...] = ()
    review_checkpoints: tuple[str, ...] = ()
    uncertainty: tuple[str, ...] = ()
    stop_conditions: tuple[str, ...] = ()
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("plan", self.goal_id + "|".join(self.steps)))


@dataclass(frozen=True)
class Artifact:
    """Produced or inspected object that can be reviewed."""

    title: str
    content: str
    goal_id: str
    origin: str
    kind: str = "runtime-output"
    context_id: str | None = None
    review_status: str = "unreviewed"
    metadata: Mapping[str, Any] = field(default_factory=dict)
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("artifact", self.goal_id + self.title + self.origin))


@dataclass(frozen=True)
class ExecutionResult:
    """Result of executing a plan."""

    status: str
    artifacts: tuple[Artifact, ...] = ()
    notes: tuple[str, ...] = ()


@dataclass(frozen=True)
class ReviewResult:
    """Review output for artifacts or runtime decisions."""

    status: str
    findings: tuple[str, ...] = ()
    memory_candidates: tuple[str, ...] = ()


@dataclass(frozen=True)
class MemoryRecord:
    """Durable or reusable information."""

    content: str
    scope: str
    source: str
    provenance: Mapping[str, Any] = field(default_factory=dict)
    accepted: bool = True
    created_at: datetime = field(default_factory=_now)
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", stable_id("memory", self.scope + self.content))


@dataclass(frozen=True)
class TraceEvent:
    """One canonical lifecycle trace event."""

    stage: str
    message: str
    metadata: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=_now)


@dataclass(frozen=True)
class RuntimeTrace:
    """Trace of lifecycle responsibilities."""

    events: tuple[TraceEvent, ...] = ()

    def add(self, stage: str, message: str, **metadata: Any) -> "RuntimeTrace":
        return RuntimeTrace(self.events + (TraceEvent(stage=stage, message=message, metadata=metadata),))


@dataclass(frozen=True)
class Completion:
    """Final lifecycle result."""

    status: str
    goal: Goal
    context: Context
    plan: Plan
    artifacts: tuple[Artifact, ...]
    review: ReviewResult
    memory_updates: tuple[MemoryRecord, ...]
    trace: RuntimeTrace

