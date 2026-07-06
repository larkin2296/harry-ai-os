"""Build a runtime with the selected engine from web selections.

This module only wires existing components together. It sets API keys into the
environment (where the engine clients read them) before constructing the LLM
engine components, and never modifies runtime or engine behavior.
"""

from __future__ import annotations

import os
from typing import Any

from runtime import Goal, ReferenceRuntime
from runtime.models import Completion

ENGINES = ("default", "claude", "codex")

# Which config key each engine needs, and the env var it maps to.
_ENGINE_REQUIREMENTS = {
    "claude": ("anthropic_api_key", "ANTHROPIC_API_KEY"),
    "codex": ("openai_api_key", "OPENAI_API_KEY"),
}


class RunRequestError(Exception):
    """Raised when a run request cannot be satisfied (bad selection or missing key)."""


def langgraph_available() -> bool:
    """Return whether the LangGraph runtime can be imported."""

    try:
        import langgraph  # noqa: F401
    except ImportError:
        return False
    return True


def available_runtimes() -> tuple[str, ...]:
    return ("reference", "langgraph") if langgraph_available() else ("reference",)


def build_components(engine_name: str, config: dict[str, Any]) -> dict[str, Any]:
    """Return planner/execution_engine/review_engine kwargs for a runtime.

    For the default engine this returns empty kwargs so the runtime falls back
    to its built-in deterministic components.
    """

    if engine_name == "default":
        return {}

    if engine_name in _ENGINE_REQUIREMENTS:
        config_key, env_var = _ENGINE_REQUIREMENTS[engine_name]
        key = config.get(config_key)
        if not key:
            raise RunRequestError(f"engine '{engine_name}' requires the {env_var} key to be configured")
        os.environ[env_var] = str(key)

    if engine_name == "claude":
        from engines.claude import ClaudeExecutionEngine, ClaudePlanner, ClaudeReviewEngine

        return {
            "planner": ClaudePlanner(),
            "execution_engine": ClaudeExecutionEngine(),
            "review_engine": ClaudeReviewEngine(),
        }

    if engine_name == "codex":
        from engines.codex import CodexExecutionEngine, CodexPlanner, CodexReviewEngine

        return {
            "planner": CodexPlanner(),
            "execution_engine": CodexExecutionEngine(),
            "review_engine": CodexReviewEngine(),
        }

    raise RunRequestError(f"unknown engine '{engine_name}' (expected one of {', '.join(ENGINES)})")


def build_runtime(
    runtime_name: str,
    engine_name: str,
    config: dict[str, Any],
    context_budget: int | None = None,
) -> Any:
    """Construct the selected runtime wired with the selected engine."""

    components = build_components(engine_name, config)
    if context_budget is not None:
        components["context_budget"] = context_budget

    if runtime_name == "reference":
        return ReferenceRuntime(**components)

    if runtime_name == "langgraph":
        if not langgraph_available():
            raise RunRequestError("the langgraph runtime requires the 'langgraph' package to be installed")
        from runtimes.langgraph import LangGraphRuntime

        return LangGraphRuntime(**components)

    raise RunRequestError(f"unknown runtime '{runtime_name}' (expected reference or langgraph)")


def run_goal(
    runtime_name: str,
    engine_name: str,
    goal: Goal,
    config: dict[str, Any],
    context_budget: int | None = None,
) -> Completion:
    """Build the selected runtime and execute a goal through it."""

    runtime = build_runtime(runtime_name, engine_name, config, context_budget)
    return runtime.run(goal)
