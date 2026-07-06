"""Shared lifecycle state for the LangGraph runtime.

The state fields correspond to the portable graph contract in
``graph/README.md`` and the core model entities in ``runtime/models``.
"""

from __future__ import annotations

from typing import TypedDict

from runtime.interfaces import ISkill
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
    RuntimeTrace,
)


class LifecycleState(TypedDict, total=False):
    """State passed between lifecycle nodes."""

    goal: Goal
    capabilities: tuple[Capability, ...]
    selected_skills: tuple[ISkill, ...]
    provider_items: tuple[ContextItem, ...]
    memory_records: tuple[MemoryRecord, ...]
    context: Context
    plan: Plan
    execution: ExecutionResult
    artifacts: tuple[Artifact, ...]
    review: ReviewResult
    memory_updates: tuple[MemoryRecord, ...]
    trace: RuntimeTrace
    status: str
