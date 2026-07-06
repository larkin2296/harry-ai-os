# Lifecycle

This document defines lifecycle expectations shared by Harry AI OS entities.

Lifecycle stages describe specification state and operational state. They do not require a specific runtime implementation.

## Design Lifecycle

Design artifacts move through these stages:

1. Proposed
2. Draft
3. Review
4. Accepted
5. Deprecated
6. Superseded
7. Retired

## Proposed

An entity, contract, or extension has been suggested but not specified.

Proposed artifacts MUST NOT be treated as normative.

## Draft

The artifact is written enough for discussion but may contain unresolved questions.

Draft artifacts MUST clearly identify unstable areas.

## Review

The artifact is ready for structured review.

Review SHOULD evaluate correctness, boundaries, compatibility, testability, and alignment with immutable principles.

## Accepted

The artifact is part of the canonical specification.

Accepted artifacts MAY be implemented by runtimes.

## Deprecated

The artifact remains valid but SHOULD NOT be used for new designs.

Deprecation MUST identify replacement guidance when available.

## Superseded

The artifact has been replaced by a newer specification or RFC.

Superseded artifacts remain part of design history.

## Retired

The artifact is no longer valid for conforming implementations.

Retirement SHOULD be rare and SHOULD include migration guidance.

## Operational Lifecycle

Runtime instances of entities may move through these conceptual stages:

1. Declared
2. Discovered
3. Selected
4. Bound
5. Applied
6. Reviewed
7. Recorded

## Declared

An entity publishes its contract, metadata, and supported lifecycle stages.

## Discovered

Another entity or runtime becomes aware of the entity through a registry, provider, configuration, or adapter.

## Selected

The entity is chosen as relevant to a goal, context, plan, or review.

Selection MUST be traceable when it influences behavior.

## Bound

The entity is connected to task-specific inputs, constraints, context, or runtime state.

Binding MUST NOT change the entity's canonical meaning.

## Applied

The entity participates in planning, context assembly, execution, memory retrieval, or review.

## Reviewed

The entity's behavior, output, or selection is evaluated against requirements and principles.

## Recorded

Important decisions, outputs, provenance, and review findings are preserved according to the relevant specification.

