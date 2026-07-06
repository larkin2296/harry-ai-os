# Roadmap

This roadmap defines six milestones for Harry AI OS. The sequence is intentionally documentation-first and specification-first.

## M1: Project Design

Status: current milestone.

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

## M3: Validation Framework

Purpose: make the specifications testable.

Planned work:

- add documentation linting rules
- add schema validation for structured specifications
- add conformance fixtures for skills, memory, planners, and review
- add example tasks that can be evaluated across assistants
- define compatibility levels for implementations

Success criteria:

- contributors can verify that a skill or memory document follows project conventions
- changes can be reviewed against objective checks
- test fixtures make assistant behavior comparable across hosts

## M4: Reference Runtime

Purpose: implement a minimal runtime that exercises the core specifications without taking over the architecture.

Planned work:

- load skill specifications
- retrieve scoped memory
- run a basic planner protocol
- execute simple workflow graphs
- call review checks
- produce traceable execution records

Success criteria:

- the runtime demonstrates the architecture end to end
- the runtime remains replaceable
- implementation choices do not leak into the core specification

## M5: Assistant Adapters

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

## M6: Ecosystem and Governance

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
