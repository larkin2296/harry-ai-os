# Entity Relationships

Harry AI OS entities exist to separate responsibilities while allowing composition.

The canonical relationship model is:

```text
Capability
  ↓
Skill
  ↓
Provider
  ↓
Context
  ↓
Planner
  ↓
Execution
  ↓
Artifact
  ↓
Review
  ↓
Memory
```

This diagram is a conceptual flow, not a strict runtime sequence.

## Why Capability Precedes Skill

Capability is the general abstraction for possible behavior. Skill is one specialized form of Capability.

This prevents Skill from becoming a catch-all for tools, policies, providers, adapters, and runtime actions.

## Why Skill Relates to Provider

A Skill may be exposed by a Provider. A Skill may also require Providers for examples, constraints, or source material.

This relationship allows a runtime to discover skill guidance without making every skill responsible for retrieval.

## Why Provider Relates to Context

Providers supply candidate material. Context decides what becomes available for a specific cognitive step.

This prevents providers from injecting information invisibly.

## Why Context Relates to Planner

The Planner needs Context to produce a Plan.

The Planner may request additional Context, but Context assembly remains a distinct responsibility so that selection, filtering, compression, and provenance can be reviewed.

## Why Planner Relates to Execution

The Planner produces structure for work. Execution carries out that structure.

Execution is not a core entity because runtime mechanics remain implementation-specific. The Reference Model defines Execution as a lifecycle stage so implementations can preserve behavior without sharing runtime internals.

## Why Execution Relates to Artifact

Execution produces or modifies Artifacts. Artifacts make execution observable.

## Why Artifact Relates to Review

Review evaluates whether Artifacts and related decisions satisfy requirements.

Review may also evaluate plans before execution and context before planning.

## Why Review Relates to Memory

Review findings can identify durable lessons, corrections, or decisions that may become Memory.

Review does not automatically write Memory. Memory updates require explicit ownership, provenance, and lifecycle rules.

## Cross-Relationships

Some relationships are not shown in the primary flow:

- Memory may act as a Provider for Context.
- Review may evaluate Context, Planner, Skill, Provider, Adapter, or Memory behavior.
- Adapter may render Context, Plans, Skills, and Review findings for a host environment.
- Capability may be selected by Planner or exposed by Provider.
- Context may include selected Skill guidance and retrieved Memory.

## Forbidden Relationship Patterns

Conforming designs MUST avoid:

- Skills that silently own Memory.
- Memory that injects itself without Context selection.
- Providers that bypass Context filtering.
- Planners that redefine entity contracts.
- Reviews that silently mutate artifacts.
- Adapters that change canonical semantics.
- Runtimes that hide state required for review.
