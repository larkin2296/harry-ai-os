# Immutable Principles

These principles define the stable foundation of Harry AI OS. Runtime implementations may differ, but they MUST preserve these principles to claim conformance.

## Model Agnostic

The specification MUST NOT depend on any specific model, model provider, model family, context window size, tool-calling protocol, or assistant product.

## Implementation Agnostic

The specification MUST NOT require a specific runtime, workflow engine, database, file format, orchestration library, or deployment model.

## Specification First

Core behavior MUST be specified before it is implemented.

Implementation MAY inform future revisions, but implementation MUST NOT silently define the architecture.

## Documentation First

User-facing and contributor-facing concepts SHOULD be explained before they are implemented. Documentation and specification serve different roles, but both are required for sustainable evolution.

## Composition Over Inheritance

Entities SHOULD be composed through explicit relationships instead of inheriting broad behavior from ambiguous parent concepts.

Composition keeps capabilities, providers, context, planning, review, memory, and adapters independently replaceable.

## Explicit Contracts

Every core entity MUST have declared responsibilities, non-responsibilities, inputs, outputs, lifecycle, relationships, and ownership.

## No Hidden State

State that affects assistant behavior MUST be inspectable, attributable, and reviewable.

An implementation MUST NOT rely on untracked context, memory, or adapter behavior to change outcomes.

## Deterministic Behavior

Where deterministic behavior is possible, the specification SHOULD require it.

Where probabilistic or model-dependent behavior is unavoidable, the implementation MUST expose the inputs, constraints, and decision record needed for review.

## Minimal Coupling

Entities MUST NOT depend on implementation details of other entities. A Planner may request Context; it must not know how every Provider retrieves information. An Adapter may render Context; it must not redefine Context.

## Extensibility by Design

The specification MUST allow new skills, providers, memory types, planners, review checks, adapters, and runtimes without rewriting core definitions.

## Traceability

Important decisions MUST preserve provenance. This includes context inclusion, memory retrieval, skill selection, planning decisions, review findings, and adapter transformations.

## Human Governability

The system MUST remain understandable and governable by human maintainers. Automation must not remove the ability to inspect, reject, override, or revise decisions.

