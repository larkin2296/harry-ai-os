# Architecture

Harry AI OS is designed as a cognitive operating layer for AI assistants. Its architecture is specification-first: the repository should define stable concepts, contracts, and validation rules before it defines runtimes or integrations.

The most important architectural decision is separation of concerns:

- the **core specification** defines what the system means
- **capability modules** define reusable behavior
- the **context layer** defines how task-relevant information is selected, prioritized, filtered, compressed, and injected
- **runtime adapters** connect those capabilities to specific assistants and tools
- **validation** proves that capabilities behave as documented

No assistant, model provider, or workflow engine owns the architecture.

## Architectural Principles

- **Model-agnostic**: the system must not depend on one model family or provider.
- **Implementation-agnostic**: LangGraph, custom runtimes, local scripts, hosted services, and future engines should all be possible.
- **Docs first**: new behavior begins as design documentation before implementation.
- **RFC-governed**: major architectural changes should be proposed and reviewed through RFCs before implementation.
- **Capability-oriented**: skills, memory, planning, graph execution, and review should be independently understandable and testable.
- **Composable**: capabilities should combine through clear contracts, not shared hidden prompt state.
- **Auditable**: important behavior should be inspectable by maintainers and contributors.
- **Portable**: the same cognitive layer should be usable by many host assistants.

## System Layers

```text
┌─────────────────────────────────────────────────────────────┐
│ Host Assistants                                             │
│ Codex, Claude Code, ChatGPT, Cursor, Gemini CLI, others      │
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────┐
│ Assistant Adapters                                           │
│ Tool bindings, context loading, response conventions          │
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────┐
│ Cognitive Core Specification                                 │
│ Context, skills, memory, planner, graph, review, principles   │
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────┐
│ Runtime Implementations                                      │
│ LangGraph, custom orchestrators, local runners, future engines│
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────▼──────────────────────────────┐
│ Validation and Governance                                    │
│ Tests, examples, compatibility, review, versioning            │
└─────────────────────────────────────────────────────────────┘
```

The stack is intentionally not a strict dependency chain. For example, a simple assistant may use skills and memory conventions without using a graph runtime. A mature implementation may use the full planner, graph, review, and validation layers.

## Core Specification

The core specification defines the vocabulary and contracts of the operating system.

It should eventually answer:

- What is a skill?
- What is memory?
- What is context?
- How is context assembled from providers?
- What is a plan?
- What is a graph node or transition?
- What must review verify?
- How does an assistant decide which capability to use?
- How does a runtime prove conformance?

The core specification should remain small. It should define stable boundaries and extension points rather than every possible implementation detail.

## RFC Process

Major architectural changes should move through the RFC process before implementation.

RFCs are used to challenge assumptions, compare alternatives, expose unresolved questions, and record design decisions. They are especially important for changes that affect core concepts such as context, skills, memory, planning, graph semantics, review, runtime compatibility, and assistant adapters.

Accepted RFCs permit implementation work. Draft RFCs are discussion artifacts, not binding architecture.

The RFC index is maintained in [docs/rfcs/README.md](docs/rfcs/README.md).

## Context Layer

The Context Layer is a proposed architectural boundary for assembling task-relevant information.

It should answer:

- Which providers may supply context?
- Which context is relevant to the current task?
- How should context be prioritized?
- What should be filtered out?
- What should be compressed?
- How should memory and skills be injected?
- How should token budget be managed across assistants?
- How should context decisions be reviewed?

The Context Layer is not a memory store, not a planner, and not a prompt template. It is the layer that turns candidate information into a controlled context package for planning, execution, or review.

This concept is currently proposed in [RFC-0001: Context Layer](docs/rfcs/RFC-0001-context-layer.md). Until the RFC is accepted, the Context Layer should be treated as an architectural candidate rather than a finalized contract.

## Skills

Skills are reusable capability modules. A skill should describe a specialized behavior that can be loaded by an assistant when a task matches its scope.

A mature skill should include:

- purpose and trigger conditions
- required context
- operating procedure
- expected inputs and outputs
- constraints and safety boundaries
- validation examples
- version and compatibility metadata

Skills should not be giant prompts. They should be structured specifications that assistants and runtimes can interpret consistently.

Skill guidance may later be injected through the Context Layer, but skill selection and skill execution should not be hidden inside ad hoc prompt assembly.

## Memory

Memory is explicit context that survives beyond a single assistant turn or task. It must be scoped, inspectable, and correctable.

The architecture should support multiple memory types:

- **profile memory**: durable user or organization preferences
- **project memory**: repository-specific decisions and conventions
- **episodic memory**: summaries of prior work sessions
- **semantic memory**: reusable knowledge extracted from repeated work
- **procedural memory**: learned workflows or runbooks

Memory must include provenance. A runtime should be able to explain where a memory came from, when it was last updated, and why it was retrieved.

Memory should be treated as a context provider, not as context itself. Retrieved memory should pass through explicit relevance, scope, freshness, and provenance checks before it influences assistant behavior.

## Planner

The planner turns goals into ordered work. It should coordinate context, available skills, memory, constraints, tools, and review expectations.

The planner should not become the only owner of context assembly. It may request additional context, but context selection, filtering, compression, and injection need reviewable boundaries.

The planner is not necessarily an autonomous agent loop. It can be as simple as a documented planning protocol or as sophisticated as a graph-backed runtime.

The planner should support:

- goal interpretation
- task decomposition
- capability selection
- dependency ordering
- uncertainty handling
- progress tracking
- stop conditions
- review handoff

The planner must remain replaceable. It should not be tied to one orchestration library.

## Graph

The graph layer represents work as nodes, transitions, state, and dependencies. It is optional at the architecture level but important for complex workflows.

Graph concepts may include:

- task nodes
- context assembly nodes
- review nodes
- memory retrieval nodes
- skill execution nodes
- human approval nodes
- failure and retry paths
- state snapshots

Graph definitions should be portable. A graph can later be implemented in LangGraph, another workflow engine, or a custom runtime.

## Review

Review is the quality layer. It checks whether assistant behavior and outputs satisfy the task, project principles, safety constraints, and evidence requirements.

Review should eventually support:

- requirements coverage
- factual consistency
- implementation risk
- test adequacy
- documentation quality
- memory correctness
- architecture alignment
- assistant collaboration quality

Review is not only final QA. It should be available before, during, and after work.

## Future LangGraph Integration

LangGraph is a strong candidate for a future reference implementation because it supports graph-based workflows, state transitions, and agent orchestration.

However, Harry AI OS must not become a LangGraph-only project.

LangGraph should be treated as:

- one runtime adapter
- one reference implementation
- one way to execute portable graph specifications

The project should first define graph contracts in implementation-neutral terms. LangGraph integration can then map those contracts to LangGraph nodes, edges, state, reducers, and execution policies.

## Extension Points

Future contributors should be able to extend the system by adding:

- new skill specifications
- new memory types or stores
- new planner strategies
- new graph runtimes
- new review checks
- new assistant adapters
- new validation fixtures

Each extension should document its contract, compatibility expectations, and validation strategy before implementation.

## Architectural Risks

- **Prompt drift**: if behavior is encoded only in prose prompts, it becomes hard to test and maintain.
- **Runtime lock-in**: if LangGraph or any other engine shapes the core too early, portability suffers.
- **Assistant lock-in**: if one host assistant receives special assumptions, the system stops being model-agnostic.
- **Opaque memory**: if memory lacks provenance and scope, it becomes unsafe and hard to correct.
- **Over-automation**: if planning becomes autonomous too early, contributors may lose inspectability.
- **Documentation sprawl**: if every idea becomes a document without hierarchy, the project becomes difficult to navigate.

The design should actively resist these risks.
