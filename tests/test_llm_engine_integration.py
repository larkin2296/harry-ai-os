"""Integration tests for LLM engine components in runtimes."""

from __future__ import annotations

import pytest

from engines.common import LLMExecutionEngine, LLMPlanner, LLMReviewEngine
from runtime import Goal, ReferenceRuntime, SimpleContextProvider, SimpleMemory, SimpleSkill


class FakeChatClient:
    def __init__(self, responses):
        self._responses = list(responses)

    def complete(self, system: str, user: str) -> str:
        return self._responses.pop(0)


def make_components():
    client = FakeChatClient(
        (
            '{"steps": ["draft artifact"], "review_checkpoints": ["review"], "uncertainty": [], "stop_conditions": []}',
            '{"title": "LLM Artifact", "content": "reviewable artifact", "notes": ["executed"]}',
            '{"status": "accepted", "findings": [], "memory_candidates": ["llm engines are replaceable"]}',
        )
    )
    return LLMPlanner(client), LLMExecutionEngine(client), LLMReviewEngine(client)


def run_runtime(runtime_cls):
    planner, execution_engine, review_engine = make_components()
    return runtime_cls(
        skills=(SimpleSkill("review", "review", "review output", trigger_keywords=("review",)),),
        providers=(SimpleContextProvider("docs", ("review context",)),),
        memory=SimpleMemory(),
        planner=planner,
        execution_engine=execution_engine,
        review_engine=review_engine,
    ).run(Goal(objective="review the llm artifact"))


def test_llm_components_run_in_reference_runtime():
    completion = run_runtime(ReferenceRuntime)

    assert completion.status == "completed"
    assert completion.artifacts[0].title == "LLM Artifact"
    assert completion.review.memory_candidates == ("llm engines are replaceable",)
    assert len(completion.memory_updates) == 1
    assert completion.memory_updates[0].content == "llm engines are replaceable"


def test_llm_components_run_in_langgraph_runtime():
    pytest.importorskip("langgraph")
    from runtimes.langgraph import LangGraphRuntime

    completion = run_runtime(LangGraphRuntime)

    assert completion.status == "completed"
    assert completion.artifacts[0].title == "LLM Artifact"
    assert len(completion.memory_updates) == 1

