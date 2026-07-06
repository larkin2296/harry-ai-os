# Adapter

## Purpose

An Adapter translates canonical Harry AI OS entities into the interface of a specific host assistant, runtime, model environment, or tool environment.

Adapters preserve portability by isolating host-specific behavior.

## Responsibilities

An Adapter MUST define:

- target host or runtime
- supported entities
- translation boundaries
- unsupported features
- fidelity limitations
- error behavior
- traceability guarantees

## Non-Responsibilities

An Adapter MUST NOT:

- redefine canonical entity semantics
- silently change Context meaning
- bypass Review requirements
- store hidden Memory
- make host-specific behavior part of the core specification
- hide lossy transformations

## Lifecycle

An Adapter follows this lifecycle:

1. Declared
2. Configured
3. Bound to host environment
4. Used for translation
5. Reviewed for fidelity
6. Updated or retired

## Inputs

An Adapter MAY consume:

- Context
- Plan
- Skill guidance
- Capability metadata
- Review findings
- Memory-derived context
- host capability declarations

## Outputs

An Adapter MAY produce:

- host-compatible representation
- translation metadata
- unsupported feature report
- fidelity warning
- Review target

## Relationships

- Adapter renders canonical entities for host environments.
- Adapter may expose host capabilities as Capability metadata.
- Review may evaluate Adapter fidelity.
- Runtime may depend on Adapter translation.
- Adapter must preserve provenance from Context and Memory where possible.

## Ownership

Adapter owners are responsible for compatibility with the target host and accurate translation of canonical entities.

Core specification owners are responsible for entity semantics.

## Examples

- An adapter for an assistant that accepts only text.
- An adapter for an assistant that supports structured attachments.
- An adapter for a graph runtime that needs state objects.

## Future Extension Points

- adapter compatibility matrix
- host feature declaration
- translation fidelity levels
- adapter conformance tests
- adapter fallback behavior
- multi-host handoff support

