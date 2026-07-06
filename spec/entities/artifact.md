# Artifact

## Purpose

An Artifact is a produced or inspected object that can be traced, reviewed, accepted, revised, rejected, recorded, or considered for Memory update.

Artifacts make work observable across runtimes.

## Responsibilities

An Artifact MUST define:

- purpose
- scope
- origin
- relationship to Goal when applicable
- producing lifecycle stage when applicable
- relevant Context or provenance when applicable
- Review status when applicable

## Non-Responsibilities

An Artifact MUST NOT:

- become Memory automatically
- hide its origin
- redefine the Context that produced it
- replace Review
- require a specific storage format
- require a specific host assistant representation

## Lifecycle

An Artifact follows this lifecycle:

1. Proposed or generated
2. Identified
3. Scoped
4. Reviewed
5. Accepted, revised, rejected, superseded, or recorded
6. Considered for Memory update when relevant

## Inputs

An Artifact MAY originate from:

- Plan
- Context assembly
- Execution
- Review
- Memory update
- Adapter transformation

## Outputs

An Artifact MAY produce:

- Review target
- Review finding input
- Memory candidate
- completion evidence
- future Context candidate
- supersession record

## Relationships

- Planner may produce Plan Artifacts.
- Context Builder may produce Context package Artifacts.
- Execution may produce output Artifacts.
- Review evaluates Artifacts.
- Memory Update may convert selected Artifact knowledge into Memory.
- Adapter may transform Artifacts for host environments.

## Ownership

Artifact ownership belongs to the lifecycle stage or entity that produced it.

Acceptance ownership belongs to the maintainer, user, runtime, or review process responsible for the relevant Goal.

## Examples

- A Plan.
- A Context package.
- A Review finding set.
- A generated documentation change.
- A Memory candidate.

## Future Extension Points

- artifact metadata model
- artifact acceptance states
- artifact provenance requirements
- artifact review criteria
- artifact retention policy
- artifact transformation fidelity

