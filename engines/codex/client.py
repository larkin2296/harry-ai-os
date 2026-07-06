"""OpenAI ChatClient adapter."""

from __future__ import annotations

from typing import Any

from engines.common.client import EngineError


class OpenAIChatClient:
    """Thin OpenAI adapter for provider-neutral LLM components."""

    def __init__(self, model: str = "gpt-5.5", client: Any = None) -> None:
        if client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:
                raise EngineError("openai package is required for OpenAIChatClient") from exc

            client = OpenAI()

        self._client = client
        self._model = model

    def complete(self, system: str, user: str) -> str:
        try:
            response = self._client.chat.completions.create(
                model=self._model,
                messages=[
                    {"role": "developer", "content": system},
                    {"role": "user", "content": user},
                ],
            )
        except Exception as exc:
            raise EngineError("openai completion failed") from exc

        return response.choices[0].message.content or ""

