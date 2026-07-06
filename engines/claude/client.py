"""Anthropic Claude ChatClient adapter."""

from __future__ import annotations

from typing import Any

from engines.common.client import EngineError


class AnthropicChatClient:
    """Thin Anthropic adapter for provider-neutral LLM components."""

    def __init__(self, model: str = "claude-opus-4-8", max_tokens: int = 4096, client: Any = None) -> None:
        if client is None:
            try:
                import anthropic
            except ImportError as exc:
                raise EngineError("anthropic package is required for AnthropicChatClient") from exc

            client = anthropic.Anthropic()

        self._client = client
        self._model = model
        self._max_tokens = max_tokens

    def complete(self, system: str, user: str) -> str:
        try:
            response = self._client.messages.create(
                model=self._model,
                max_tokens=self._max_tokens,
                system=system,
                messages=[{"role": "user", "content": user}],
            )
        except Exception as exc:
            raise EngineError("anthropic completion failed") from exc

        return "".join(block.text for block in response.content if getattr(block, "type", None) == "text")

