"""Python contracts for the reference interfaces.

The repository's canonical interface definitions are language-agnostic
documents in ``interfaces/``. These ABCs are the minimal Python expression of
those contracts for the reference runtime.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, Protocol

from runtime.models.entities import (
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


class IArtifact(Protocol):
    """Marker protocol for reviewable artifacts."""

    id: str
    title: str
    content: str
    goal_id: str
    origin: str


class ICapability(ABC):
    """Contract for discoverable possible behavior."""

    @abstractmethod
    def capability(self) -> Capability:
        """Return the capability metadata."""

    @abstractmethod
    def is_applicable(self, goal: Goal, context: Context | None = None) -> bool:
        """Return whether this capability is relevant to the goal."""


class ISkill(ICapability):
    """Contract for documented procedural capabilities."""

    @abstractmethod
    def guidance(self) -> str:
        """Return skill guidance that may be injected into context."""

    @abstractmethod
    def dependencies(self) -> tuple[str, ...]:
        """Return declared dependency identifiers."""


class IContextProvider(ABC):
    """Contract for providers that supply candidate context."""

    @abstractmethod
    def provide(self, goal: Goal, selected_skills: Iterable[ISkill]) -> tuple[ContextItem, ...]:
        """Return candidate context items."""


class IMemory(ABC):
    """Contract for memory retrieval and update."""

    @abstractmethod
    def retrieve(self, goal: Goal) -> tuple[MemoryRecord, ...]:
        """Return candidate memory records."""

    @abstractmethod
    def update(self, goal: Goal, review: ReviewResult, artifacts: Iterable[Artifact]) -> tuple[MemoryRecord, ...]:
        """Persist justified memory updates and return accepted records."""


class IPlanner(ABC):
    """Contract for turning goal and context into a plan."""

    @abstractmethod
    def plan(self, goal: Goal, context: Context, capabilities: Iterable[Capability], skills: Iterable[ISkill]) -> Plan:
        """Produce an ordered plan."""


class IExecutionEngine(ABC):
    """Contract for bounded plan execution."""

    @abstractmethod
    def execute(self, goal: Goal, context: Context, plan: Plan, skills: Iterable[ISkill]) -> ExecutionResult:
        """Carry out a plan and produce artifacts."""


class IReviewEngine(ABC):
    """Contract for evaluating artifacts and outcomes."""

    @abstractmethod
    def review(self, goal: Goal, context: Context, plan: Plan, result: ExecutionResult) -> ReviewResult:
        """Review execution result and artifacts."""

