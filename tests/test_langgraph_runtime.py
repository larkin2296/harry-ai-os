"""Parity tests between the LangGraph runtime and the reference runtime.

The portable graph contract requires a conforming graph runtime to produce
a Completion equivalent to the Runtime Kernel's for the same components and
the same Goal. These tests are skipped when LangGraph is not installed so
the reference runtime keeps its zero-dependency guarantee.
"""

from __future__ import annotations

import pytest

pytest.importorskip("langgraph")

from runtime.core.engine import ReferenceRuntime
from runtime.kernel.lifecycle import KERNEL_LIFECYCLE
from runtimes.langgraph import LangGraphRuntime


@pytest.fixture
def completions(review_skill, docs_provider, make_memory, goal):
    reference = ReferenceRuntime(
        skills=[review_skill],
        providers=[docs_provider],
        memory=make_memory(),
    ).run(goal)
    langgraph = LangGraphRuntime(
        skills=[review_skill],
        providers=[docs_provider],
        memory=make_memory(),
    ).run(goal)
    return reference, langgraph


def test_trace_stage_sequences_match(completions):
    reference, langgraph = completions

    langgraph_stages = tuple(event.stage for event in langgraph.trace.events)
    reference_stages = tuple(event.stage for event in reference.trace.events)
    assert langgraph_stages == reference_stages == KERNEL_LIFECYCLE


def test_completion_and_review_status_match(completions):
    reference, langgraph = completions

    assert langgraph.status == reference.status
    assert langgraph.review.status == reference.review.status
    assert langgraph.review.findings == reference.review.findings


def test_plan_parity(completions):
    reference, langgraph = completions

    assert langgraph.plan.steps == reference.plan.steps
    assert langgraph.plan.selected_skill_ids == reference.plan.selected_skill_ids
    assert langgraph.plan.selected_capability_ids == reference.plan.selected_capability_ids


def test_artifact_parity(completions):
    reference, langgraph = completions

    assert [a.content for a in langgraph.artifacts] == [a.content for a in reference.artifacts]
    assert [a.title for a in langgraph.artifacts] == [a.title for a in reference.artifacts]
    assert [a.origin for a in langgraph.artifacts] == [a.origin for a in reference.artifacts]


def test_context_parity(completions):
    reference, langgraph = completions

    assert [i.content for i in langgraph.context.items] == [i.content for i in reference.context.items]
    assert langgraph.context.selected_skill_ids == reference.context.selected_skill_ids
    assert langgraph.context.decision_record == reference.context.decision_record


def test_memory_update_parity(completions):
    reference, langgraph = completions

    assert [r.content for r in langgraph.memory_updates] == [r.content for r in reference.memory_updates]
    assert [r.scope for r in langgraph.memory_updates] == [r.scope for r in reference.memory_updates]


def test_context_budget_is_respected(review_skill, docs_provider, make_memory, goal):
    reference = ReferenceRuntime(
        skills=[review_skill],
        providers=[docs_provider],
        memory=make_memory(),
        context_budget=6,
    ).run(goal)
    langgraph = LangGraphRuntime(
        skills=[review_skill],
        providers=[docs_provider],
        memory=make_memory(),
        context_budget=6,
    ).run(goal)

    assert langgraph.context.budget == reference.context.budget == 6
    assert [i.content for i in langgraph.context.items] == [i.content for i in reference.context.items]
