"""Tests for OpenAIChatClient using a stub SDK client."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

pytest.importorskip("openai")

from engines.codex import OpenAIChatClient


class StubCompletions:
    def __init__(self):
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(
            choices=(SimpleNamespace(message=SimpleNamespace(content='{"ok": true}')),)
        )


class StubChat:
    def __init__(self):
        self.completions = StubCompletions()


class StubOpenAIClient:
    def __init__(self):
        self.chat = StubChat()


def test_openai_chat_client_uses_chat_completions_with_developer_message():
    stub = StubOpenAIClient()
    client = OpenAIChatClient(client=stub)

    text = client.complete("system prompt", "user prompt")

    assert text == '{"ok": true}'
    assert stub.chat.completions.kwargs["model"] == "gpt-5.5"
    assert stub.chat.completions.kwargs["messages"] == [
        {"role": "developer", "content": "system prompt"},
        {"role": "user", "content": "user prompt"},
    ]

