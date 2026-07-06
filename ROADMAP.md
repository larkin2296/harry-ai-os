# Roadmap

This roadmap defines the staged evolution of Harry AI OS. The sequence is intentionally documentation-first, specification-first, reference-model-first, and interface-first.

## M1: Project Design

Purpose: establish the project as an open-source AI operating system rather than a prompt repository or agent framework.

Deliverables:

- professional README
- architecture document
- roadmap
- assistant collaboration guide
- contribution guide
- foundational docs for vision, principles, workflow, skills, memory, and review
- empty top-level directories for future work

Success criteria:

- the project has a clear identity
- the architecture is model-agnostic and implementation-agnostic
- future implementation work has a stable design foundation
- no AI logic or runtime code is introduced

## M2: Architecture and RFC Process

Purpose: establish the design process and begin core architecture discussion through RFCs before implementation.

Planned work:

- establish the RFC process
- require accepted RFCs before major implementation
- open RFC-0001 for the Context Layer
- review whether the existing architecture has the right boundaries
- define a skill specification format
- define memory taxonomy, scope rules, and provenance requirements
- define context provider concepts and context budget questions
- define planner inputs, outputs, and lifecycle
- define portable graph concepts
- define review check categories
- define compatibility and versioning conventions

Success criteria:

- major architecture changes have a documented proposal path
- RFCs can remain unresolved without blocking useful discussion
- Context Layer is either accepted, revised, or rejected with documented reasoning
- contributors can write a skill specification without inventing structure
- memory behavior can be discussed without binding to a database
- planning and graph concepts are clear before runtime implementation
- review can be validated against documented expectations

## M2.5: Foundation Specification

Purpose: define the canonical vocabulary, contracts, relationships, lifecycles, and responsibilities of Harry AI OS before implementation begins.

Planned work:

- create the `spec/` directory as the normative specification surface
- define immutable principles
- define canonical terminology
- define entity contracts for Capability, Skill, Provider, Context, Memory, Planner, Artifact, Review, and Adapter
- define lifecycle stages shared by entities
- define relationships between entities
- align RFC-0001 with the Foundation Specification
- update architecture documentation to distinguish explanation from specification

Success criteria:

- multiple independent teams could read the specification and implement compatible runtimes
- documentation and specification have clear responsibilities
- core entities have explicit responsibilities and non-responsibilities
- future implementation work has a conformance target
- no runtime, LangGraph integration, Python, or executable code is introduced

## M3: Reference Model

Purpose: define the canonical behavior of a conforming implementation without implementing a runtime.

Planned work:

- create the `reference/` directory as the reference behavior surface
- define the canonical execution lifecycle from Goal to Completion
- define reference behavior for Context assembly
- define reference behavior for Planner decisions
- define reference behavior for Review evaluation
- define reference behavior for Memory retrieval and update
- define reference behavior for Provider resolution
- define reference behavior for Artifacts
- update the Foundation Specification if the reference behavior exposes missing entities or weak boundaries

Success criteria:

- independent teams can understand how conforming implementations should behave
- execution flow is defined without APIs, storage, file formats, or runtime mechanics
- Context, Skills, Planner, Review, Memory, Providers, and Artifacts have clear behavioral roles
- specification gaps exposed by the Reference Model are corrected
- no runtime, LangGraph integration, Python, or executable code is introduced

## M4: Reference Interfaces

Purpose: define canonical language-agnostic contracts that every conforming runtime must implement or explicitly declare unsupported.

Planned work:

- create the `interfaces/` directory as the runtime contract surface
- define ICapability
- define ISkill
- define IContextProvider
- define IMemory
- define IPlanner
- define IReviewEngine
- define IExecutionEngine
- define IArtifact
- introduce the Core Model as the first-class entity relationship specification
- strengthen Skill metadata, capability, dependency, priority, constraint, and lifecycle requirements
- formalize the Context lifecycle: Collect, Normalize, Rank, Filter, Compress, Inject, Use, Review, Expire, Record

Success criteria:

- future runtimes have language-agnostic conformance targets
- interfaces define contracts without programming APIs or runtime implementation details
- Core Model, Reference Model, and Reference Interfaces are aligned
- Skill and Context specifications are strong enough to support interface conformance
- no runtime, LangGraph integration, Python, or executable code is introduced

## M5: Reference Runtime

Purpose: implement a minimal runtime that exercises the core specifications without taking over the architecture.

Planned work:

- create the `runtime/` directory
- create the Runtime Kernel as the shared execution core
- implement entity registration
- implement capability discovery
- implement dependency resolution
- implement lifecycle orchestration
- implement execution dispatching
- implement interface validation
- implement framework-independent Python models for Goal, Capability, Artifact, Context, Plan, Review, and Memory records
- implement Python ABCs for the reference interfaces
- implement SimpleMemory
- implement SimpleContextProvider
- implement SimpleSkill
- implement DefaultPlanner
- implement DefaultExecutionEngine
- implement DefaultReviewEngine
- implement the canonical execution lifecycle from Goal to Completion
- keep every default component replaceable

Success criteria:

- the runtime demonstrates the specification, reference model, and interfaces end to end
- future runtimes can reuse the Runtime Kernel instead of rebuilding orchestration
- the runtime remains replaceable
- implementation choices do not leak into the core specification or reference interfaces
- no LangGraph, external orchestration library, or LLM provider is introduced
- correctness and readability are prioritized over completeness

## M6: LangGraph Runtime

Status: complete.

Purpose: prove that the Runtime Kernel and the canonical lifecycle are portable across orchestration engines by implementing the first graph-backed runtime.

Planned work:

- open and accept RFC-0002 for the portable graph contract and LangGraph runtime
- define the implementation-neutral graph contract in `graph/`
- implement the LangGraph runtime in `runtimes/langgraph/`, delegating all lifecycle behavior to the Runtime Kernel
- add packaging with LangGraph as an optional dependency
- add the first conformance test suite: reference runtime baseline plus parity tests between the two runtimes
- add a runnable example demonstrating equivalent Completions

Success criteria:

- the LangGraph runtime produces a Completion equivalent to the Runtime Kernel for the same components and goal
- the reference runtime keeps its zero-dependency guarantee and its tests pass without LangGraph installed
- no changes to the core specification, reference interfaces, or Runtime Kernel are required
- no LLM or model provider is introduced

## M7: Claude Runtime

Status: complete.

Purpose: introduce the first LLM-backed engine components using the Claude API.

Planned work:

- accept RFC-0003 for LLM-backed engine components
- create provider-neutral LLM engine scaffolding under `engines/common/`
- implement ClaudePlanner, ClaudeExecutionEngine, and ClaudeReviewEngine against the existing IPlanner, IExecutionEngine, and IReviewEngine contracts
- expose the Anthropic SDK as an optional dependency
- verify the components work unchanged in both the reference runtime and the LangGraph runtime
- test with mocked clients; provide a real-API example gated by an API key

Success criteria:

- intelligence lives in replaceable components, not in runtimes or the kernel
- the same components plug into both runtimes without modification
- no component becomes mandatory and no provider lock-in is introduced
- the base runtime keeps its zero-dependency guarantee

## M8: Codex Runtime

Status: complete.

Purpose: prove provider independence by implementing the same engine components against a second model provider.

Planned work:

- accept RFC-0004 for the Codex engine components
- implement CodexPlanner, CodexExecutionEngine, and CodexReviewEngine using the OpenAI SDK as an optional dependency
- reuse the component patterns, tests, and examples established in M7

Success criteria:

- two independent LLM providers power the same contracts interchangeably
- switching providers requires configuration, not architecture changes
- OpenAI SDK usage stays isolated to `engines/codex/`

## M9: Assistant Adapters

Purpose: make Harry AI OS usable across real assistant environments.

Planned work:

- define adapter contracts
- add initial adapters for selected host assistants
- document assistant-specific limitations
- test the same skill and memory behavior across multiple hosts
- define handoff patterns between assistants

Success criteria:

- the same cognitive layer can be used by more than one assistant
- adapter-specific behavior is isolated
- assistant portability can be demonstrated with examples

## M10: Ecosystem and Governance

Purpose: prepare the project for broader open-source contribution and long-term maintenance.

Planned work:

- define governance and decision-making processes
- establish versioning and compatibility policy
- publish extension guidelines
- maintain a catalog of approved skills and memory patterns
- document security, privacy, and review expectations
- support external runtime and adapter implementations

Success criteria:

- contributors can extend the project safely
- maintainers can evolve the architecture without breaking compatibility unexpectedly
- the project becomes a reusable framework for the wider AI assistant ecosystem
