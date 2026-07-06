# Core Model

The Core Model defines the first-class entities of Harry AI OS and their canonical relationships.

The Core Model is normative. Future specifications, reference models, interfaces, runtimes, adapters, validation suites, and examples must preserve these entity meanings.

## First-Class Entities

The first-class entities are:

- Capability
- Skill
- Provider
- Context
- Memory
- Planner
- Artifact
- Review
- Adapter

Execution is not a first-class entity. Execution is a reference lifecycle stage and runtime responsibility.

## Entity Roles

| Entity | Role |
| --- | --- |
| Capability | Defines possible behavior |
| Skill | Defines documented procedural capability |
| Provider | Supplies candidate information or metadata |
| Context | Bounds task-relevant information for a cognitive step |
| Memory | Preserves durable or reusable information |
| Planner | Structures work from Goal, Context, Constraints, and Capabilities |
| Artifact | Makes produced or inspected work observable |
| Review | Evaluates work against requirements and principles |
| Adapter | Translates canonical entities to host-specific representations |

## Canonical Relationship Graph

```text
Capability
  ↓ specializes into
Skill
  ↓ may be exposed by
Provider
  ↓ supplies candidates to
Context
  ↓ informs
Planner
  ↓ guides
Execution
  ↓ produces
Artifact
  ↓ is evaluated by
Review
  ↓ may propose updates to
Memory
  ↓ may later provide candidates to
Context
```

Adapters sit at the boundary between the Core Model and host environments. They may translate any first-class entity, but they must not redefine entity meaning.

## Core Model Invariants

- Capability MUST remain broader than Skill.
- Skill MUST remain a documented Capability, not a hidden prompt.
- Provider MUST remain a source boundary, not final context authority.
- Context MUST remain bounded and step-specific.
- Memory MUST remain durable or reusable information, not implicit Context.
- Planner MUST structure work, not own all retrieval or review.
- Artifact MUST be reviewable and traceable.
- Review MUST evaluate; it must not silently mutate reviewed objects.
- Adapter MUST translate; it must not redefine.

## Core Model and Interfaces

Reference Interfaces bind runtime behavior to the Core Model.

An implementation may use any internal architecture, but it must expose behavior compatible with the reference interfaces for the entities it claims to support.

## Core Model and Reference Model

The Reference Model defines how Core Model entities interact over time.

The Core Model defines what the entities are. The Reference Model defines how conforming implementations should behave when using them.

## Core Model and Runtime Implementations

Runtime implementations must declare:

- supported first-class entities
- supported reference interfaces
- unsupported or partially supported behavior
- known semantic deviations
- adapter limitations

Partial implementations are allowed only when limitations are explicit.

