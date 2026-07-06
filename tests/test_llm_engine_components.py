"""Tests for provider-neutral LLM engine components."""

from __future__ import annotations

import pytest

from engines.common import EngineResponseError, LLMExecutionEngine, LLMPlanner, LLMReviewEngine, parse_json_object
from runtime.models import Context, ContextItem, ExecutionResult, Goal
from runtime.core.components import SimpleSkill


class FakeChatClient:
    def __init__(self, responses):
        self._responses = list(responses)
        self.calls = []

    def complete(self, system: str, user: str) -> str:
        self.calls.append((system, user))
        return self._responses.pop(0)


def test_parse_json_object_accepts_plain_fenced_and_noisy_json():
    assert parse_json_object('{"value": 1}') == {"value": 1}
    assert parse_json_object('```json\n{"value": 2}\n```') == {"value": 2}
    assert parse_json_object('prefix {"value": 3} suffix') == {"value": 3}


def test_parse_json_object_rejects_malformed_json():
    with pytest.raises(EngineResponseError):
        parse_json_object("not json")


def test_llm_planner_outputs_plan(goal):
    client = FakeChatClient(
        (
            '{"steps": ["draft"], "review_checkpoints": ["review"], "uncertainty": ["none"], "stop_conditions": ["blocked"]}',
        )
    )
    skill = SimpleSkill("review-skill", "review", "review carefully")
    context = Context(goal_id=goal.id, items=(ContextItem("ctx", "test"),))

    plan = LLMPlanner(client).plan(goal, context, (), (skill,))

    assert plan.goal_id == goal.id
    assert plan.steps == ("draft",)
    assert plan.review_checkpoints == ("review",)
    assert plan.selected_skill_ids == (skill.capability().id,)
    assert client.calls


def test_llm_execution_engine_outputs_execution_result(goal):
    client = FakeChatClient(('{"title": "Artifact", "content": "Body", "notes": ["done"]}',))
    skill = SimpleSkill("review-skill", "review", "review carefully")
    context = Context(goal_id=goal.id)
    plan = LLMPlanner(FakeChatClient(('{"steps": ["draft"]}',))).plan(goal, context, (), (skill,))

    result = LLMExecutionEngine(client).execute(goal, context, plan, (skill,))

    assert result.status == "completed"
    assert result.notes == ("done",)
    assert len(result.artifacts) == 1
    artifact = result.artifacts[0]
    assert artifact.title == "Artifact"
    assert artifact.content == "Body"
    assert artifact.origin == "LLMExecutionEngine"
    assert artifact.metadata["plan_id"] == plan.id


def test_llm_review_engine_outputs_review_result(goal):
    client = FakeChatClient(
        ('{"status": "accepted", "findings": ["ok"], "memory_candidates": ["remember this"]}',)
    )
    context = Context(goal_id=goal.id)
    plan = LLMPlanner(FakeChatClient(('{"steps": ["draft"]}',))).plan(goal, context, (), ())
    result = ExecutionResult(status="completed")

    review = LLMReviewEngine(client).review(goal, context, plan, result)

    assert review.status == "accepted"
    assert review.findings == ("ok",)
    assert review.memory_candidates == ("remember this",)


def test_llm_review_engine_normalizes_unknown_status(goal):
    client = FakeChatClient(('{"status": "maybe", "findings": [], "memory_candidates": []}',))
    context = Context(goal_id=goal.id)
    plan = LLMPlanner(FakeChatClient(('{"steps": ["draft"]}',))).plan(goal, context, (), ())

    review = LLMReviewEngine(client).review(goal, context, plan, ExecutionResult(status="completed"))

    assert review.status == "changes_requested"

