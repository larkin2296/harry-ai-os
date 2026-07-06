# Foundation Specification

This directory defines the canonical specification of Harry AI OS.

Documents under `docs/` explain the system. Documents under `spec/` define the system. Future implementations, runtimes, adapters, validation suites, and examples must conform to this specification or clearly declare non-conformance.

This specification is not an implementation plan. It does not choose a model, runtime, workflow engine, database, file format, or assistant product.

## Scope

The Foundation Specification defines:

- canonical terminology
- entity contracts
- lifecycle rules
- ownership boundaries
- relationships between entities
- immutable design principles
- compatibility expectations for future implementations

It does not define:

- runtime internals
- storage schemas
- workflow engine APIs
- assistant-specific instructions
- product integrations
- executable behavior

## Normative Language

The specification uses the following terms:

- **MUST** means a requirement for conformance.
- **MUST NOT** means a prohibited behavior for conformance.
- **SHOULD** means a strong recommendation that may be violated only with documented justification.
- **MAY** means an optional behavior.

## Specification Structure

```text
spec/
├── README.md
├── principles.md
├── language.md
├── glossary.md
├── core-model.md
├── architecture.md
├── lifecycle.md
├── relationships.md
└── entities/
    ├── adapter.md
    ├── artifact.md
    ├── capability.md
    ├── context.md
    ├── memory.md
    ├── planner.md
    ├── provider.md
    ├── review.md
    └── skill.md
```

## Conformance

A conforming implementation MUST:

- preserve the canonical definitions in this specification
- keep core entities distinguishable
- expose or record enough metadata for review
- avoid hidden state that changes behavior without traceability
- declare which entities and lifecycle stages it supports
- document any intentional deviation from this specification

Conformance does not require every entity to be implemented in a complete runtime. A minimal runtime MAY implement only a subset if it clearly declares its compatibility level and unsupported entities.

## Stability

The specification is intended to be more stable than implementation documents, examples, or RFC drafts.

Changes to this directory SHOULD require an RFC when they alter entity meaning, lifecycle rules, relationships, or immutable principles.
