# Memory

## Purpose

Memory is durable or reusable information that may influence future Context when selected through explicit retrieval and injection rules.

Memory preserves useful knowledge without making hidden state authoritative.

## Responsibilities

Memory MUST define:

- content
- scope
- source provenance
- owner or subject
- timestamp or version
- confidence or status when applicable
- retrieval conditions
- update policy
- correction or forgetting policy

## Non-Responsibilities

Memory MUST NOT:

- inject itself directly into assistant behavior
- replace Context
- replace user input
- override current evidence without review
- hide provenance
- store information without a declared scope

## Lifecycle

Memory follows this lifecycle:

1. Candidate
2. Proposed
3. Accepted
4. Retrieved
5. Injected into Context
6. Reviewed
7. Updated, corrected, deprecated, or forgotten

## Inputs

Memory MAY originate from:

- user instruction
- project decision
- repeated workflow
- Review finding
- accepted Artifact
- external source with provenance

## Outputs

Memory MAY produce:

- retrieved memory record
- confidence metadata
- provenance metadata
- correction request
- forgetting record
- Context candidate

## Relationships

- Memory may act as a Provider for Context.
- Context decides whether retrieved Memory is included.
- Review may evaluate Memory relevance, freshness, and correctness.
- Planner may use Memory only after it is included in Context.
- Adapter may render Memory-derived Context but must preserve provenance.

## Ownership

Memory ownership belongs to the scope that the Memory describes: user, project, organization, runtime, or community specification.

The Memory system owner is responsible for retrieval, correction, and forgetting behavior.

## Examples

- A project decision that RFCs are required before implementation.
- A durable user preference that documentation should be concise.
- A repeated workflow that has been reviewed and accepted.

## Future Extension Points

- memory type registry
- provenance schema
- retention policy
- correction workflow
- forgetting workflow
- confidence model
- privacy classification

