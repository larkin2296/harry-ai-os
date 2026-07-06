# Reference Model

The Reference Model defines how a conforming Harry AI OS implementation should behave.

The Foundation Specification defines entities and contracts. The Reference Model defines the canonical behavior that connects those entities during work.

This directory is not an implementation. It does not define APIs, storage, file formats, prompts, graph engines, or runtime internals.

## Purpose

The Reference Model exists so independent teams can implement compatible runtimes without needing private coordination.

A conforming implementation should be able to explain:

- how a Goal becomes work
- how Capabilities are discovered
- how Skills participate
- how Providers are resolved
- how Context is assembled
- how the Planner makes decisions
- how execution is bounded
- how Artifacts are produced
- how Review evaluates outcomes
- how Memory is updated
- how Completion is determined

## Canonical Execution Lifecycle

The canonical execution lifecycle is:

```text
Goal
  ↓
Capability Discovery
  ↓
Skill Selection
  ↓
Provider Resolution
  ↓
Context Assembly
  ↓
Planning
  ↓
Execution
  ↓
Artifact Generation
  ↓
Review
  ↓
Memory Update
  ↓
Completion
```

This lifecycle is behavioral, not procedural code. A runtime may combine, repeat, skip, or pause stages when justified, but it must preserve the semantic responsibilities of each stage.

## Reference Model Documents

- [execution-model.md](execution-model.md) defines the canonical lifecycle and stage responsibilities.
- [context-builder.md](context-builder.md) defines reference behavior for assembling Context.
- [planner.md](planner.md) defines reference Planner behavior.
- [review-engine.md](review-engine.md) defines reference Review behavior.
- [memory-engine.md](memory-engine.md) defines reference Memory update behavior.
- [provider-engine.md](provider-engine.md) defines reference Provider resolution behavior.
- [artifact-model.md](artifact-model.md) defines reference Artifact behavior.

## Conformance

A conforming implementation MUST preserve the meaning of lifecycle stages even if it implements them differently.

For example, a runtime may perform Provider Resolution and Context Assembly together internally, but it must still be able to explain which Providers supplied candidate material and why specific Context was included or excluded.

## Non-Goals

The Reference Model does not define:

- runtime APIs
- graph nodes
- storage schemas
- message formats
- file formats
- model prompts
- scheduling mechanisms
- distributed systems behavior
- LangGraph integration

