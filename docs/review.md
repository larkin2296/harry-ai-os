# Review

Review is the quality layer of Harry AI OS.

It helps assistants and humans determine whether work satisfies the goal, follows the architecture, respects constraints, and is ready to trust.

## Purpose

Review should make assistant output more reliable and maintainable.

It should catch:

- missed requirements
- architectural drift
- unsupported claims
- stale memory usage
- missing or excessive context
- unsafe assumptions
- weak tests or validation
- unclear documentation
- poor portability across assistants

## Review Timing

Review can happen:

- before work starts, to challenge the plan
- during work, to catch drift
- after work, to verify the result
- after repeated work, to improve memory and skills

## Review Categories

Future review checks may include:

- requirements coverage
- evidence quality
- context selection quality
- architecture alignment
- implementation independence
- model independence
- testability
- security and privacy
- maintainability
- documentation quality

## Review Outputs

A review should produce actionable findings.

Good findings identify:

- the issue
- the risk
- the affected artifact
- the expected correction

For context-related issues, review should be able to ask why a source was included, omitted, filtered, compressed, or injected.

Review should not become vague criticism. It should improve the work.

## Review and Learning

Review findings may become future improvements to skills, memory, planner rules, graph design, or documentation.

Learning from review should be deliberate and traceable.
