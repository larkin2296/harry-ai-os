# Portable Graph Contract

This directory defines the implementation-neutral graph contract for Harry AI OS.

The contract describes how the canonical execution lifecycle is expressed as a graph of nodes, edges, and shared state. It is normative for graph-backed runtimes and deliberately avoids the vocabulary of any specific workflow engine. LangGraph, other workflow engines, and custom orchestrators are all possible implementations.

The design decision behind this contract is recorded in [RFC-0002](../docs/rfcs/RFC-0002-langgraph-runtime.md).

## Nodes

Each canonical lifecycle stage is one node. The stage identifiers are shared with the Runtime Kernel (`runtime/kernel/lifecycle.py`):

```text
goal
  ↓
capability_discovery
  ↓
skill_selection
  ↓
provider_resolution
  ↓
context_assembly
  ↓
planning
  ↓
execution_dispatch
  ↓
artifact_collection
  ↓
review
  ↓
memory_update
  ↓
completion
```

A node owns exactly one stage responsibility. A node must not absorb the responsibilities of a neighboring stage.

## Edges

The main path is linear and follows the canonical stage order above.

Engines may add failure paths, retry paths, or human approval paths as extensions, but the canonical stages must remain present, distinct, and ordered. An extension path must not skip review or memory update on the way to completion.

## State

Nodes communicate only through shared lifecycle state. Node functions must not exchange information through hidden channels such as globals or engine-specific side storage.

The state fields correspond to the core model entities (`runtime/models/entities.py`):

| Field | Entity | Written by |
| --- | --- | --- |
| goal | Goal | goal |
| capabilities | Capability | capability_discovery |
| selected_skills | Skill references | skill_selection |
| provider_items | ContextItem | provider_resolution |
| memory_records | MemoryRecord | context_assembly (retrieval) |
| context | Context | context_assembly |
| plan | Plan | planning |
| execution | ExecutionResult | execution_dispatch |
| artifacts | Artifact | artifact_collection |
| review | ReviewResult | review |
| memory_updates | MemoryRecord | memory_update |
| trace | RuntimeTrace | every node |
| status | Completion status | completion |

## Trace

Every node must record a trace event for its stage using the shared stage identifier. The trace makes graph execution reviewable and comparable across runtimes.

## Component Reuse

Graph runtimes orchestrate; they do not implement lifecycle behavior.

A conforming graph runtime must delegate stage behavior to the Runtime Kernel components (registry, resolver, dispatcher, executor) or provide behavior proven equivalent. Reimplementing resolution, dispatch, review, or memory update logic inside node functions creates drift and is non-conforming.

Graph runtimes must not:

- call an LLM or model provider from orchestration code
- implement provider internals, memory storage, planning algorithms, or review policy
- modify core models, interfaces, or kernel semantics

## Conformance

For the same registered components and the same Goal, a conforming graph runtime must produce a Completion equivalent to the Runtime Kernel's:

- the same plan steps
- the same artifact content
- the same review status
- the same memory updates
- the same trace stage sequence

Parity is verified by the shared test fixtures under `tests/`.

## Implementations

| Runtime | Engine | Location |
| --- | --- | --- |
| LangGraph runtime | LangGraph | `runtimes/langgraph/` |
