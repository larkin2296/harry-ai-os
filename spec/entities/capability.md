# Capability

## Purpose

A Capability defines a discoverable unit of possible behavior that can be selected, composed, constrained, and reviewed.

Capability is the broadest behavior abstraction in Harry AI OS.

## Responsibilities

A Capability MUST define:

- what behavior it represents
- when it is applicable
- what inputs it may require
- what outputs it may produce
- what constraints apply
- how it can be selected
- how it can be reviewed

## Non-Responsibilities

A Capability MUST NOT:

- define runtime execution mechanics
- silently retrieve context
- store durable memory by itself
- bypass review
- depend on a specific model or assistant

## Lifecycle

A Capability follows the shared lifecycle:

1. Declared
2. Discovered
3. Selected
4. Bound
5. Applied
6. Reviewed
7. Recorded

## Inputs

A Capability MAY accept:

- Goal
- Context
- Constraints
- selected Memory
- Provider metadata
- prior Review findings

## Outputs

A Capability MAY produce:

- Artifact
- decision record
- required Context request
- Review target
- Memory candidate

## Relationships

- A Skill is a documented Capability.
- A Planner may select Capabilities.
- A Provider may expose Capability metadata.
- Review may evaluate Capability selection or output.
- Adapter may translate Capability metadata for a host environment.

## Ownership

The Capability owner is responsible for its contract, lifecycle state, compatibility notes, and reviewability.

Runtime owners are responsible for declaring how they discover and apply Capabilities.

## Examples

- A reusable code review ability.
- A documentation drafting ability.
- A context compression ability.
- A repository inspection ability.

These examples are conceptual and do not define implementation.

## Future Extension Points

- capability registries
- compatibility levels
- capability versioning
- capability dependency declarations
- capability selection policies
- capability validation suites

