# Architecture

Harry AI OS is designed as a cognitive operating layer for AI assistants. Its architecture is specification-first: the repository should define stable concepts, contracts, and validation rules before it defines runtimes or integrations.

The canonical system definition lives in [spec/](spec/). Documents under [docs/](docs/) explain the system; specifications under [spec/](spec/) define the system; [reference/](reference/) defines canonical behavior; [interfaces/](interfaces/) defines runtime-facing contracts.

The most important architectural decision is separation of concerns:

- the **core specification** defines what the system means
- **capabilities** define discoverable units of possible behavior
- **skills** define documented procedural capabilities
- **providers** define explicit source boundaries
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
│ Capability, skill, provider, context, memory, planner, artifact, review │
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

## Foundation Specification

The Foundation Specification defines the vocabulary and contracts of the operating system.

It defines:

- What is a capability?
- What is a skill?
- What is a provider?
- What is memory?
- What is context?
- How is context assembled from providers?
- What is a plan?
- What is an artifact?
- What must review verify?
- What is an adapter?
- How do entities relate?
- How does a runtime declare conformance?

The Foundation Specification should remain stable. It defines boundaries and extension points rather than runtime implementation details.

The current specification entry point is [spec/README.md](spec/README.md).

## Reference Model

The Reference Model defines how conforming implementations should behave while preserving the Foundation Specification.

It describes lifecycle behavior such as Goal interpretation, Capability Discovery, Skill Selection, Provider Resolution, Context Assembly, Planning, Execution, Artifact Generation, Review, Memory Update, and Completion.

The Reference Model is not a runtime, API, graph design, storage design, or implementation plan. The current reference entry point is [reference/README.md](reference/README.md).

## Reference Interfaces

Reference Interfaces define the contracts that conforming runtimes must implement or explicitly declare unsupported.

They are language-agnostic and do not define programming APIs, methods, schemas, storage, or file formats. They bind runtimes to the Core Model and Reference Model without prescribing implementation.

The interface entry point is [interfaces/README.md](interfaces/README.md).

## Reference Runtime

The Reference Runtime is the first canonical implementation of the Foundation Specification, Reference Model, and Reference Interfaces.

It is intentionally minimal, framework-independent, and written in plain Python. It does not use LangGraph, external orchestration libraries, or LLM provider integrations.

The runtime entry point is [runtime/README.md](runtime/README.md).

## Runtime Kernel

The Runtime Kernel is the canonical execution core shared by future runtime implementations.

It owns entity registration, capability discovery, dependency resolution, lifecycle orchestration, execution dispatching, and interface validation. It does not own provider internals, memory storage, planning algorithms, review policy, LangGraph integration, or LLM calls.

The kernel entry point is [runtime/kernel/README.md](runtime/kernel/README.md).

## LLM Engine Components

LLM-backed intelligence lives in replaceable engine components under [engines/](engines/).

These components implement existing interfaces such as `IPlanner`, `IExecutionEngine`, and `IReviewEngine`. Runtimes consume them through the same contracts used by deterministic default components.

The provider-neutral layer in `engines/common/` owns prompt construction, JSON response parsing, and shared component behavior. Provider-specific packages such as `engines/claude/` and `engines/codex/` only adapt SDK calls to the `ChatClient` contract.

This keeps orchestration in runtimes and intelligence in components. Switching model providers should not require changes to the Runtime Kernel, Reference Runtime, LangGraph Runtime, core models, or reference interfaces.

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

The Foundation Specification defines Context as a canonical entity. [RFC-0001: Context Layer](docs/rfcs/RFC-0001-context-layer.md) remains Draft and discusses whether the project should accept a dedicated Context Layer or Context Assembly boundary around that entity.

Until the RFC is accepted, Context is canonical, but the exact layer mechanics for provider composition, token budget, filtering, compression, and injection remain under discussion.

## Capabilities

A Capability is a discoverable unit of possible behavior that can be selected, composed, constrained, and reviewed.

Capability is broader than Skill. This distinction prevents Skill from becoming a catch-all for tools, procedures, policies, and runtime actions.

## Skills

Skills are documented Capabilities. A skill should describe a specialized behavior that can be loaded by an assistant when a task matches its scope.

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

## Providers

Providers supply candidate information, metadata, or capability descriptions through explicit contracts.

Providers do not decide final Context inclusion unless a Context policy grants that role. This separation prevents repository files, memory systems, skill registries, or tool outputs from injecting themselves invisibly.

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

## Adapters

Adapters translate canonical entities into host-specific or runtime-specific interfaces.

Adapters must preserve entity semantics. They may render Context, Plans, Skills, Memory-derived information, and Review findings for a host environment, but they must not redefine those entities.

## LangGraph Runtime

The LangGraph runtime is the first graph-backed runtime implementation. It was accepted through [RFC-0002](docs/rfcs/RFC-0002-langgraph-runtime.md) and lives in [runtimes/langgraph/](runtimes/langgraph/).

Harry AI OS is not a LangGraph project. LangGraph is treated as:

- one runtime adapter
- one implementation of the portable graph contract
- an optional dependency that the core never requires

The graph contract is defined in implementation-neutral terms in [graph/README.md](graph/README.md). The LangGraph runtime maps that contract onto LangGraph nodes, edges, and state while delegating all lifecycle behavior to the Runtime Kernel. Parity tests verify that it produces Completions equivalent to the reference runtime. Future graph runtimes can implement the same contract with other workflow engines.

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
