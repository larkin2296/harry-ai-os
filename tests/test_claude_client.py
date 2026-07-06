"""Tests for AnthropicChatClient using a stub SDK client."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

pytest.importorskip("anthropic")

from engines.claude import AnthropicChatClient


class StubMessages:
    def __init__(self):
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(
            content=(
                SimpleNamespace(type="text", text='{"ok": '),
                SimpleNamespace(type="text", text="true}"),
                SimpleNamespace(type="tool_use", text="ignored"),
            )
        )


class StubAnthropicClient:
    def __init__(self):
        self.messages = StubMessages()


def test_anthropic_chat_client_uses_messages_api_without_removed_sampling_params():
    stub = StubAnthropicClient()
    client = AnthropicChatClient(client=stub)

    text = client.complete("system prompt", "user prompt")

    assert text == '{"ok": true}'
    assert stub.messages.kwargs["model"] == "claude-opus-4-8"
    assert stub.messages.kwargs["max_tokens"] == 4096
    assert stub.messages.kwargs["system"] == "system prompt"
    assert stub.messages.kwargs["messages"] == [{"role": "user", "content": "user prompt"}]
    assert "temperature" not in stub.messages.kwargs
    assert "top_p" not in stub.messages.kwargs
    assert "top_k" not in stub.messages.kwargs
    assert "thinking" not in stub.messages.kwargs

