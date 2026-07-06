# Provider

## Purpose

A Provider supplies candidate information, metadata, or capability descriptions to another entity through an explicit contract.

Provider is a source boundary, not a decision authority.

## Responsibilities

A Provider MUST define:

- what it can provide
- retrieval or discovery conditions
- scope
- freshness expectations
- provenance guarantees
- trust assumptions
- cost or budget impact when applicable
- refusal or error behavior

## Non-Responsibilities

A Provider MUST NOT:

- decide final Context inclusion unless separately authorized by Context policy
- mutate Memory unless it also declares Memory ownership
- select the final Plan
- hide source provenance
- require a specific model or runtime

## Lifecycle

A Provider follows this lifecycle:

1. Declared
2. Discovered
3. Queried or requested
4. Responded
5. Selected or rejected by consuming entity
6. Reviewed
7. Updated or retired

## Inputs

A Provider MAY accept:

- query
- Goal
- Context request
- scope
- constraints
- budget limits
- authorization policy

## Outputs

A Provider MAY produce:

- Context candidates
- Capability metadata
- Skill metadata
- Memory records
- provenance metadata
- refusal response
- freshness metadata

## Relationships

- Provider supplies candidate material to Context.
- Provider may expose Capabilities or Skills.
- Memory may be implemented behind a Provider role.
- Review may evaluate Provider output quality.
- Adapter may translate Provider access into host-specific mechanisms.

## Ownership

Provider owners are responsible for source correctness, declared scope, retrieval behavior, and provenance.

Consuming entities own selection decisions.

## Examples

- A repository documentation provider.
- A project memory provider.
- A skill registry provider.
- A review history provider.

## Future Extension Points

- provider contract schema
- provider trust levels
- provider authorization rules
- provider freshness policy
- provider ranking interface
- provider compatibility tests

