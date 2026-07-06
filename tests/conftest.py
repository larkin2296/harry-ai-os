"""Shared fixtures for runtime conformance tests."""

from __future__ import annotations

import pytest

from runtime.core.components import SimpleContextProvider, SimpleSkill, SimpleMemory
from runtime.models import Goal, MemoryRecord


@pytest.fixture
def review_skill() -> SimpleSkill:
    return SimpleSkill(
        name="review-skill",
        description="review produced work",
        guidance="review the artifact against the goal and constraints",
        trigger_keywords=("review",),
        priority=5,
    )


@pytest.fixture
def docs_provider() -> SimpleContextProvider:
    return SimpleContextProvider(
        name="docs",
        items=("review checklist for the project", "unrelated legacy notes"),
        priority=1,
    )


@pytest.fixture
def seeded_memory_records() -> tuple[MemoryRecord, ...]:
    return (
        MemoryRecord(
            content="the project prefers small reviewable changes",
            scope="project",
            source="tests",
        ),
    )


@pytest.fixture
def make_memory(seeded_memory_records):
    def _make() -> SimpleMemory:
        return SimpleMemory(records=seeded_memory_records)

    return _make


@pytest.fixture
def goal() -> Goal:
    return Goal(
        objective="review the project artifact",
        constraints=("keep the review small",),
        expected_outcome="a reviewed artifact",
    )
