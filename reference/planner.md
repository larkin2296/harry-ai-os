# Planner Reference Behavior

The Planner reference behavior defines how a conforming implementation turns a Goal and Context into a Plan.

It does not define a planning algorithm.

## Purpose

The Planner structures work so execution is bounded, reviewable, and aligned with the Goal.

## Inputs

The Planner may consume:

- Goal
- Constraints
- Context
- discovered Capabilities
- selected Skills
- Provider limitations
- prior Review findings
- runtime support declarations

## Reference Behavior

A conforming Planner SHOULD:

1. Interpret the Goal.
2. Identify success conditions.
3. Identify constraints and non-goals.
4. Inspect available Context.
5. Determine whether additional Context is required.
6. Select or request relevant Capabilities.
7. Decompose work into ordered steps.
8. Identify dependencies.
9. Define Review checkpoints.
10. Define stop, blocked, or escalation conditions.
11. Produce a Plan.

## Capability Decisions

The Planner may select Capabilities, but selection MUST remain traceable.

The Planner SHOULD NOT select a Capability only because it exists. Capability selection should be justified by Goal fit, Context, constraints, and expected outcome.

## Skill Decisions

The Planner may use selected Skill guidance to shape the Plan.

The Planner MUST NOT treat Skill guidance as hidden authority. If Skill guidance affects planning, it should be part of Context or otherwise reviewable.

## Context Requests

The Planner may determine that available Context is insufficient.

When it does, it SHOULD request additional Context through the Context Builder behavior rather than directly bypassing Provider and Context responsibilities.

## Output

A Plan SHOULD define:

- intended outcome
- ordered work
- selected Capabilities
- required Artifacts
- Review checkpoints
- uncertainty
- stop conditions
- Memory update considerations when visible

## Reviewability

Review should be able to evaluate whether a Plan is aligned, overbroad, under-specified, unsafe, or unsupported by Context.

