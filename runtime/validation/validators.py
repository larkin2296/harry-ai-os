"""Minimal validation for reference runtime inputs."""

from runtime.exceptions import InvalidGoalError
from runtime.models import Goal


def validate_goal(goal: Goal) -> None:
    """Validate the minimal Goal contract required by the runtime."""

    if not isinstance(goal, Goal):
        raise InvalidGoalError("runtime expects a Goal instance")
    if not goal.objective.strip():
        raise InvalidGoalError("goal objective is required")

