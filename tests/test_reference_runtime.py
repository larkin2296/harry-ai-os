"""Baseline conformance tests for the reference runtime."""

from __future__ import annotations

from runtime.core.engine import ReferenceRuntime
from runtime.kernel.lifecycle import KERNEL_LIFECYCLE


def build_runtime(review_skill, docs_provider, make_memory) -> ReferenceRuntime:
    return ReferenceRuntime(
        skills=[review_skill],
        providers=[docs_provider],
        memory=make_memory(),
    )


def test_lifecycle_trace_follows_canonical_stage_order(review_skill, docs_provider, make_memory, goal):
    completion = build_runtime(review_skill, docs_provider, make_memory).run(goal)

    stages = tuple(event.stage for event in completion.trace.events)
    assert stages == KERNEL_LIFECYCLE


def test_lifecycle_completes_with_reviewed_artifact(review_skill, docs_provider, make_memory, goal):
    completion = build_runtime(review_skill, docs_provider, make_memory).run(goal)

    assert completion.status == "completed"
    assert completion.review.status == "accepted"
    assert len(completion.artifacts) == 1
    artifact = completion.artifacts[0]
    assert artifact.goal_id == goal.id
    assert goal.objective in artifact.content


def test_context_contains_skill_provider_and_memory_items(review_skill, docs_provider, make_memory, goal):
    completion = build_runtime(review_skill, docs_provider, make_memory).run(goal)

    kinds = {item.kind for item in completion.context.items}
    assert "skill" in kinds
    assert "provider" in kinds
    assert "memory" in kinds
    assert completion.context.selected_skill_ids == (review_skill.capability().id,)


def test_plan_records_selected_skill(review_skill, docs_provider, make_memory, goal):
    completion = build_runtime(review_skill, docs_provider, make_memory).run(goal)

    assert completion.plan.goal_id == goal.id
    assert completion.plan.steps
    assert review_skill.capability().id in completion.plan.selected_skill_ids


def test_memory_updates_come_from_review_candidates(review_skill, docs_provider, make_memory, goal):
    memory = make_memory()
    runtime = ReferenceRuntime(skills=[review_skill], providers=[docs_provider], memory=memory)
    completion = runtime.run(goal)

    assert tuple(completion.memory_updates) == memory.records[1:]
    for record in completion.memory_updates:
        assert record.source == "review"
        assert record.scope == goal.id
