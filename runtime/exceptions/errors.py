"""Exception types for the reference runtime."""


class HarryRuntimeError(Exception):
    """Base exception for reference runtime failures."""


class ValidationError(HarryRuntimeError):
    """Raised when runtime input violates a minimal contract."""


class InvalidGoalError(ValidationError):
    """Raised when a goal is missing required information."""


class LifecycleError(HarryRuntimeError):
    """Raised when the canonical lifecycle cannot proceed."""

