# Review

## Purpose

Review evaluates artifacts, decisions, plans, context choices, or outcomes against requirements, principles, and acceptance criteria.

Review is the quality and conformance layer of Harry AI OS.

## Responsibilities

Review MUST define:

- review target
- review criteria
- evidence used
- findings
- severity or priority when applicable
- required corrections or open questions
- reviewer identity or reviewing entity when applicable

## Non-Responsibilities

Review MUST NOT:

- silently modify the artifact under review
- replace the Planner
- directly mutate Memory without a memory update process
- hide evidence
- create implementation requirements outside accepted specifications

## Lifecycle

Review follows this lifecycle:

1. Requested
2. Scoped
3. Performed
4. Findings produced
5. Findings addressed, accepted, or rejected
6. Recorded
7. Reopened when new evidence appears

## Inputs

Review MAY consume:

- Goal
- Constraints
- Artifact
- Context
- Plan
- Capability output
- Memory record
- Specification
- RFC
- prior findings

## Outputs

Review produces:

- findings
- risks
- open questions
- acceptance decision
- correction requests
- Memory candidates
- specification change candidates

## Relationships

- Review may evaluate every core entity.
- Review findings may become Memory candidates.
- Planner may include Review checkpoints.
- Adapter may render Review findings for host environments.
- Provider may expose prior Review findings as Context candidates.

## Ownership

Review ownership belongs to the maintainer, runtime, or process responsible for acceptance.

The reviewing entity owns findings, not the artifact being reviewed.

## Examples

- Reviewing whether an RFC preserves implementation independence.
- Reviewing whether Context omitted required source material.
- Reviewing whether a Plan satisfies user constraints.

## Future Extension Points

- review check taxonomy
- severity model
- review evidence format
- conformance test integration
- review trace storage
- human approval workflow

