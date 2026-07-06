# Reference Interfaces

Reference Interfaces define the canonical contracts every conforming runtime must implement or explicitly declare unsupported.

Interfaces are language-agnostic. They are not programming interfaces, type definitions, schemas, APIs, or runtime classes. They describe required behavior, responsibilities, inputs, outputs, lifecycle obligations, and conformance expectations.

## Purpose

The Reference Interfaces prevent future runtimes from drifting apart.

Python, LangGraph, Claude, Codex, local, hosted, or future runtimes may implement these interfaces differently, but they must preserve the same semantics.

## Relationship to Other Layers

- `spec/` defines first-class entities.
- `reference/` defines canonical behavior over time.
- `interfaces/` defines runtime-facing contracts.
- future runtimes implement the contracts.

## Interface Set

The initial reference interfaces are:

- [ICapability](i-capability.md)
- [ISkill](i-skill.md)
- [IContextProvider](i-context-provider.md)
- [IMemory](i-memory.md)
- [IPlanner](i-planner.md)
- [IReviewEngine](i-review-engine.md)
- [IExecutionEngine](i-execution-engine.md)
- [IArtifact](i-artifact.md)

## Conformance

A conforming runtime MUST:

- declare which interfaces it supports
- preserve Core Model semantics
- preserve Reference Model lifecycle behavior
- expose traceability for behavior that affects outcomes
- report unsupported behavior explicitly
- avoid hidden state that changes decisions without reviewability

## Non-Goals

Reference Interfaces do not define:

- methods
- classes
- function signatures
- transport protocols
- data schemas
- storage formats
- service boundaries
- implementation language

## Combined Roles

A runtime may implement multiple interfaces in one internal component.

If it does, it must still preserve the separate responsibilities of each interface. For example, a component that both resolves Providers and assembles Context must still distinguish candidate supply from Context inclusion.

