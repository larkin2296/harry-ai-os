"""Factories for OpenAI-backed engine components."""

from engines.codex.client import OpenAIChatClient
from engines.common import LLMExecutionEngine, LLMPlanner, LLMReviewEngine


def CodexPlanner(**kwargs) -> LLMPlanner:
    return LLMPlanner(OpenAIChatClient(**kwargs))


def CodexExecutionEngine(**kwargs) -> LLMExecutionEngine:
    return LLMExecutionEngine(OpenAIChatClient(**kwargs))


def CodexReviewEngine(**kwargs) -> LLMReviewEngine:
    return LLMReviewEngine(OpenAIChatClient(**kwargs))

