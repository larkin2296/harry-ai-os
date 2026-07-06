"""Local configuration storage for the web application.

Configuration (including API keys) is persisted to a gitignored file at the
repository root. Secrets are never returned to the browser; only presence
flags are exposed via :func:`masked`.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

CONFIG_DIR = Path(__file__).resolve().parents[1] / ".harry-ai-os"
CONFIG_PATH = CONFIG_DIR / "config.json"

_SECRET_FIELDS = ("anthropic_api_key", "openai_api_key")
_PLAIN_FIELDS = ("default_runtime", "default_engine")

_DEFAULTS: dict[str, Any] = {
    "anthropic_api_key": "",
    "openai_api_key": "",
    "default_runtime": "reference",
    "default_engine": "default",
}


def load() -> dict[str, Any]:
    """Return the stored configuration merged over defaults."""

    config = dict(_DEFAULTS)
    if CONFIG_PATH.exists():
        try:
            stored = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            stored = {}
        if isinstance(stored, dict):
            for key in _DEFAULTS:
                if key in stored and stored[key] is not None:
                    config[key] = stored[key]
    return config


def save(patch: dict[str, Any]) -> dict[str, Any]:
    """Merge ``patch`` into the stored configuration and persist it.

    Only known fields are written. An empty string clears a secret.
    """

    config = load()
    for key in _SECRET_FIELDS + _PLAIN_FIELDS:
        if key in patch and patch[key] is not None:
            config[key] = str(patch[key])

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2), encoding="utf-8")
    _restrict_permissions(CONFIG_PATH)
    return config


def masked(config: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a browser-safe view: presence flags instead of secret values."""

    config = config or load()
    return {
        "anthropic_key_set": bool(config.get("anthropic_api_key")),
        "openai_key_set": bool(config.get("openai_api_key")),
        "default_runtime": config.get("default_runtime", "reference"),
        "default_engine": config.get("default_engine", "default"),
    }


def _restrict_permissions(path: Path) -> None:
    if os.name == "posix":
        try:
            path.chmod(0o600)
        except OSError:
            pass
