"""Provider-neutral chat client contract and response parsing helpers."""

from __future__ import annotations

import json
from typing import Any, Protocol


class EngineError(Exception):
    """Base error raised by LLM engine components."""


class EngineResponseError(EngineError):
    """Raised when an engine response cannot be parsed."""


class ChatClient(Protocol):
    """Minimal provider-neutral chat completion contract."""

    def complete(self, system: str, user: str) -> str:
        """Return a text response for the system and user prompts."""


def parse_json_object(text: str) -> dict[str, Any]:
    """Parse a JSON object from a model response.

    The parser accepts plain JSON, fenced JSON, or JSON surrounded by short
    explanatory text. It deliberately rejects arrays and scalar JSON values.
    """

    cleaned = _strip_code_fence(text.strip())
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise EngineResponseError(f"engine response did not contain a JSON object: {text[:200]!r}")

    candidate = cleaned[start : end + 1]
    try:
        parsed = json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise EngineResponseError(f"engine response JSON could not be parsed: {text[:200]!r}") from exc

    if not isinstance(parsed, dict):
        raise EngineResponseError(f"engine response JSON was not an object: {text[:200]!r}")
    return parsed


def _strip_code_fence(text: str) -> str:
    if not text.startswith("```"):
        return text

    lines = text.splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    return "\n".join(lines).strip()

