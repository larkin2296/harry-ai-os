"""Run the same Goal through the reference runtime and the LangGraph runtime.

The two runtimes share the same components and must produce equivalent
Completions. Requires the langgraph extra:

    pip install -e ".[langgraph]"
    python examples/langgraph_lifecycle.py
"""

from __future__ import annotations

from runtime.core.components import SimpleContextProvider, SimpleSkill, SimpleMemory
from runtime.core.engine import ReferenceRuntime
from runtime.models import Completion, Goal, MemoryRecord
from runtimes.langgraph import LangGraphRuntime


def build_components():
    skill = SimpleSkill(
        name="review-skill",
        description="review produced work",
        guidance="review the artifact against the goal and constraints",
        trigger_keywords=("review",),
        priority=5,
    )
    provider = SimpleContextProvider(
        name="docs",
        items=("review checklist for the project",),
        priority=1,
    )
    memory = SimpleMemory(
        records=(
            MemoryRecord(
                content="the project prefers small reviewable changes",
                scope="project",
                source="example",
            ),
        )
    )
    return skill, provider, memory


def describe(name: str, completion: Completion) -> None:
    print(f"=== {name} ===")
    print(f"status: {completion.status}")
    print(f"review: {completion.review.status}")
    print("trace stages:", " -> ".join(event.stage for event in completion.trace.events))
    for artifact in completion.artifacts:
        print(f"artifact: {artifact.title}")
        for line in artifact.content.splitlines():
            print(f"  {line}")
    print()


def main() -> None:
    goal = Goal(
        objective="review the project artifact",
        constraints=("keep the review small",),
        expected_outcome="a reviewed artifact",
    )

    skill, provider, memory = build_components()
    reference = ReferenceRuntime(skills=[skill], providers=[provider], memory=memory).run(goal)

    skill, provider, memory = build_components()
    langgraph = LangGraphRuntime(skills=[skill], providers=[provider], memory=memory).run(goal)

    describe("ReferenceRuntime", reference)
    describe("LangGraphRuntime", langgraph)

    parity = (
        reference.status == langgraph.status
        and reference.plan.steps == langgraph.plan.steps
        and [a.content for a in reference.artifacts] == [a.content for a in langgraph.artifacts]
        and [e.stage for e in reference.trace.events] == [e.stage for e in langgraph.trace.events]
    )
    print(f"parity: {'equivalent' if parity else 'DIVERGED'}")


if __name__ == "__main__":
    main()
