"""Serialize runtime results into JSON-safe structures for the browser."""

from __future__ import annotations

import dataclasses
from datetime import datetime
from typing import Any, Mapping

from runtime.models import Completion


def to_jsonable(value: Any) -> Any:
    """Recursively convert dataclasses, mappings, tuples, and datetimes."""

    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {field.name: to_jsonable(getattr(value, field.name)) for field in dataclasses.fields(value)}
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, Mapping):
        return {str(key): to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_jsonable(item) for item in value]
    return value


def completion_to_dict(completion: Completion) -> dict[str, Any]:
    """Convert a Completion into a JSON-serializable dictionary."""

    return to_jsonable(completion)
