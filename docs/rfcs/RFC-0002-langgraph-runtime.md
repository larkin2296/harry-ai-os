# RFC-0002: Portable Graph Contract and LangGraph Runtime

Status: Accepted

## Summary

This RFC proposes two things:

1. A portable, implementation-neutral graph contract that describes the canonical execution lifecycle as a graph of nodes, edges, and shared state.
2. A LangGraph runtime as the first graph-backed runtime implementation, mapping that contract onto LangGraph while reusing the existing Runtime Kernel components.

The LangGraph runtime is an orchestration adapter only. It does not call an LLM, does not implement component internals, and does not change the Foundation Specification, the Reference Model, the Reference Interfaces, or the Runtime Kernel.

## Motivation

The architecture has stated from the beginning that LangGraph is a strong candidate for a runtime implementation, and that the project must first define graph contracts in implementation-neutral terms so that LangGraph remains one adapter among many.

The Reference Runtime (M5) proved the canonical lifecycle with a plain Python loop. The next risk to retire is portability of orchestration: can the same lifecycle, the same replaceable components, and the same Completion result be produced by a fundamentally different orchestration engine without changing any specification?

A LangGraph runtime answers that question concretely. If the mapping requires changes to the kernel or the interfaces, the specifications are weaker than claimed and must be fixed. If the mapping requires no changes, the project has evidence that the Runtime Kernel is genuinely reusable.

## Problem Statement

The project needs to answer:

- How is the canonical lifecycle expressed as a graph without binding the core to one workflow engine?
- What state must flow between graph nodes?
- What may a graph runtime reuse from the Runtime Kernel, and what must it not reimplement?
- How is conformance of a graph runtime verified?

## Portable Graph Contract

The portable graph contract is defined normatively in `graph/README.md`. Its essential points:

- Each canonical lifecycle stage is a node: goal acceptance, capability discovery, skill selection, provider resolution, context assembly, planning, execution dispatch, artifact collection, review, memory update, completion.
- Nodes communicate only through shared lifecycle state whose fields correspond to the core model entities (Goal, Capability, Context, Plan, ExecutionResult, Artifact, ReviewResult, MemoryRecord, RuntimeTrace).
- The main path is linear and follows the canonical stage order. Engines may add failure, retry, or approval paths later, but the canonical stages and their order must be preserved.
- Every node records a trace event for its stage, so the trace remains reviewable and comparable across runtimes.
- A conforming graph runtime must produce a Completion equivalent to the one produced by the Runtime Kernel for the same registered components and the same Goal.

The contract deliberately avoids LangGraph vocabulary. Nodes, edges, and state are generic graph concepts that any workflow engine can implement.

## LangGraph Mapping

The LangGraph runtime lives outside the reference runtime package so that the reference runtime keeps zero external dependencies:

- Lifecycle state maps to a typed state object consumed by a LangGraph `StateGraph`.
- Each lifecycle stage maps to one LangGraph node function.
- Node functions delegate to the existing kernel components: `KernelResolver` for discovery, selection, provider resolution, memory retrieval, and context assembly; `KernelDispatcher` for planning; `KernelExecutor` for execution dispatch, artifact collection, review, and memory update.
- Edges connect the nodes in canonical stage order and the graph is compiled once per runtime instance.
- The runtime entry point mirrors the Reference Runtime constructor: it accepts capabilities, skills, providers, memory, planner, execution engine, review engine, and a context budget, and falls back to the same default components.
- `run(goal)` validates the goal, requires a ready registry, invokes the compiled graph, and returns the same Completion structure as the kernel.

Nothing in this mapping is visible to the core specification. Removing LangGraph would delete one directory and one optional dependency.

## Boundaries

The LangGraph runtime must not:

- call an LLM or any model provider
- implement provider internals, memory storage, planning algorithms, or review policy
- modify the Runtime Kernel, the reference interfaces, or the core models
- become a required dependency of the reference runtime

LLM-backed components are a separate concern. Future work will implement the existing component interfaces (IPlanner, IExecutionEngine, IReviewEngine) against model providers, and those components must be usable by both the Reference Runtime and the LangGraph runtime without modification. That work requires its own RFC.

## Verification

Conformance is verified by parity testing:

- A shared fixture registers the same skills, providers, and memory records in both the Reference Runtime and the LangGraph runtime.
- For the same Goal, the two runtimes must produce the same plan steps, the same artifact content, the same review status, the same memory updates, and the same trace stage sequence.
- The reference runtime test suite must pass without LangGraph installed; LangGraph tests are skipped when the dependency is absent.

## Alternatives Considered

### Implement the lifecycle directly in LangGraph without a portable contract

This is faster but creates exactly the runtime lock-in the architecture warns against. The graph shape would be defined by LangGraph idioms instead of by the project.

### Put the LangGraph runtime inside `runtime/`

This would give the reference runtime an optional external dependency and blur the claim that the reference runtime is framework-independent. A sibling directory keeps the dependency boundary visible in the repository layout.

### Reimplement lifecycle logic in graph nodes

Copying resolver and executor behavior into node functions would create drift between the two runtimes and make parity testing meaningless. Nodes must delegate to the kernel.

## Compatibility Considerations

- The reference runtime and its zero-dependency guarantee are unchanged.
- The kernel remains the single source of lifecycle behavior; the LangGraph runtime is a consumer.
- The portable graph contract allows future graph runtimes (other workflow engines, custom orchestrators) to be added under the same conformance rules.
- Packaging exposes LangGraph as an optional extra so installing the core never pulls orchestration dependencies.

## Open Questions

- Should the graph contract eventually define non-linear paths (failure, retry, human approval) as normative stages or as engine extensions?
- Should trace events capture graph-engine metadata (node timings, engine version) in addition to canonical stage events?
- When LLM-backed components exist, should graph runtimes expose per-node streaming or checkpointing, and does that belong in the portable contract?

## Decision

Accepted. The portable graph contract is adopted in `graph/README.md`, and the LangGraph runtime is implemented as the first graph-backed runtime under the boundaries and verification rules above.
