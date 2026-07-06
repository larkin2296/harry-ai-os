# Review Engine

The Review Engine defines reference behavior for evaluating Harry AI OS work.

It is not a required implementation component.

## Purpose

Review determines whether a Plan, Context package, Artifact, decision, or outcome satisfies applicable requirements and principles.

## Inputs

Review may consume:

- Goal
- Constraints
- Specification
- selected Skills
- Context package
- Plan
- Artifact
- Provider provenance
- Memory records
- execution record
- prior findings

## Reference Behavior

A conforming Review behavior SHOULD:

1. Identify the review target.
2. Identify applicable criteria.
3. Inspect evidence and provenance.
4. Compare the target against Goal and Constraints.
5. Check alignment with Specification.
6. Identify risks and missing evidence.
7. Produce findings.
8. Assign severity or priority when useful.
9. Recommend correction, acceptance, rejection, or follow-up.
10. Identify Memory candidates when durable learning is justified.

## Review Targets

Review may evaluate:

- Context selection
- Skill selection
- Provider output
- Plan quality
- Execution outcome
- Artifact quality
- Memory update proposal
- Adapter fidelity

## Findings

Findings SHOULD be actionable.

A finding should identify:

- issue
- risk
- affected target
- evidence
- expected resolution

## Review Outcomes

Review may result in:

- accepted
- accepted with reservations
- changes requested
- rejected
- blocked
- superseded

These outcomes are behavioral categories, not API enums.

## Memory Relationship

Review may produce Memory candidates, but it MUST NOT directly write durable Memory without Memory Update behavior.

## Reviewability of Review

Review itself should be inspectable. A conforming implementation SHOULD preserve enough evidence to explain why findings were produced.

