# Specification Architecture

The Foundation Specification defines Harry AI OS as a set of canonical entities connected by explicit contracts.

The architecture is intentionally split into specification, documentation, RFCs, and implementations:

- `spec/` defines canonical contracts.
- `docs/` explains concepts and workflows.
- `docs/rfcs/` proposes and records major design changes.
- `reference/` defines canonical behavior.
- `interfaces/` defines runtime-facing contracts.
- future runtimes implement selected parts of the specification.

## Core Model

Harry AI OS is a cognitive operating specification for AI assistants.

The core model contains these entities:

- Capability
- Skill
- Provider
- Context
- Memory
- Planner
- Artifact
- Review
- Adapter

These entities are not equal in abstraction level.

Capability is the most general behavior abstraction. Skill is a specific kind of Capability. Provider is a source boundary. Context is a bounded information package. Memory is durable information that may become Context. Planner structures work. Artifact makes produced or inspected work observable. Review evaluates work. Adapter translates the canonical model into host-specific interfaces.

## Architectural Challenge

The initial project design listed Skill, Memory, Context, Planner, Review, Provider, and Adapter as parallel concepts. This specification rejects that flat model.

A flat model is too weak for compatible implementations because it does not explain which concepts are primitives, which concepts are specializations, and which concepts are boundary components.

The Foundation Specification therefore defines a layered relationship:

```text
Principles
  ↓
Specification Contracts
  ↓
Capabilities and Providers
  ↓
Context and Memory
  ↓
Planning and Review
  ↓
Adapters and Runtimes
```

This is not an execution order. It is a dependency order for meaning.

## Specification Boundaries

The specification MUST define:

- entity meaning
- entity responsibilities
- entity relationships
- lifecycle states
- ownership boundaries
- conformance expectations

The specification MUST NOT define:

- concrete runtime implementation
- graph engine APIs
- storage schema
- assistant prompts
- provider query syntax
- adapter code

## Compatibility Model

Future runtimes SHOULD declare which entities they support:

- language conformance
- entity contract conformance
- lifecycle conformance
- relationship conformance
- review trace conformance
- adapter conformance

Partial conformance is allowed only when unsupported areas are explicit.

## Canonical Responsibility Split

- Capability defines what can be done.
- Skill defines reusable procedural capability.
- Provider supplies candidate material.
- Context selects and bounds task-relevant information.
- Memory persists reusable information.
- Planner decides work structure.
- Artifact makes work observable and reviewable.
- Review evaluates quality and conformance.
- Adapter translates canonical entities into host-specific form.

No entity may silently assume the responsibilities of another entity without declaring a combined role.

## Reference Interfaces

Reference Interfaces bind runtime implementations to this specification.

The interfaces do not define programming methods, APIs, file formats, or storage. They define behavior that conforming runtimes must preserve.

The initial interface set includes:

- ICapability
- ISkill
- IContextProvider
- IMemory
- IPlanner
- IReviewEngine
- IExecutionEngine
- IArtifact

The canonical interface entry point is [../interfaces/README.md](../interfaces/README.md).
