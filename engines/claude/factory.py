"""Factories for Anthropic-backed engine components."""

from engines.claude.client import AnthropicChatClient
from engines.common import LLMExecutionEngine, LLMPlanner, LLMReviewEngine


def ClaudePlanner(**kwargs) -> LLMPlanner:
    return LLMPlanner(AnthropicChatClient(**kwargs))


def ClaudeExecutionEngine(**kwargs) -> LLMExecutionEngine:
    return LLMExecutionEngine(AnthropicChatClient(**kwargs))


def ClaudeReviewEngine(**kwargs) -> LLMReviewEngine:
    return LLMReviewEngine(AnthropicChatClient(**kwargs))

