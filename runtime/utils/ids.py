"""Small identifier helpers."""

from __future__ import annotations

import hashlib


def stable_id(prefix: str, value: str) -> str:
    """Return a short deterministic identifier for traceable runtime objects."""

    normalized = " ".join(value.strip().lower().split())
    digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12]
    return f"{prefix}-{digest}"

