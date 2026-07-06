"""Run the reference lifecycle with OpenAI-backed engine components."""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engines.codex import CodexExecutionEngine, CodexPlanner, CodexReviewEngine
from runtime import Goal, ReferenceRuntime, SimpleContextProvider, SimpleSkill


def main() -> None:
    if not os.environ.get("OPENAI_API_KEY"):
        print("Set OPENAI_API_KEY to run the Codex engine lifecycle example.")
        return

    runtime = ReferenceRuntime(
        skills=(
            SimpleSkill(
                name="architecture-review",
                description="review architecture work",
                guidance="Keep the output architecture-focused and reviewable.",
                trigger_keywords=("architecture",),
            ),
        ),
        providers=(
            SimpleContextProvider(
                name="example-context",
                items=("Harry AI OS keeps orchestration separate from intelligence.",),
            ),
        ),
        planner=CodexPlanner(),
        execution_engine=CodexExecutionEngine(),
        review_engine=CodexReviewEngine(),
    )
    completion = runtime.run(Goal(objective="Create an architecture note for replaceable LLM engines"))
    print("Plan steps:", completion.plan.steps)
    print("Artifact:", completion.artifacts[0].content if completion.artifacts else "(none)")
    print("Review:", completion.review.status, completion.review.findings)


if __name__ == "__main__":
    main()
