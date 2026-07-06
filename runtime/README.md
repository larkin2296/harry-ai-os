# Reference Runtime

This directory contains the first reference implementation of Harry AI OS.

The Reference Runtime is intentionally small. Its purpose is correctness, readability, and architectural consistency with the Foundation Specification, Reference Model, and Reference Interfaces.

It is not production-ready. It is not optimized. It does not use LangGraph, external orchestration libraries, or any LLM provider.

## Runtime Layout

```text
runtime/
├── core/          # Lifecycle runner and default replaceable components
├── exceptions/    # Runtime-specific exception types
├── interfaces/    # Python ABCs for the reference interfaces
├── kernel/        # Canonical execution core shared by future runtimes
├── models/        # Core model data objects
├── utils/         # Small standard-library helpers
└── validation/    # Minimal runtime validation
```

## Implemented Components

- `Goal`
- `Capability`
- `Artifact`
- `SimpleSkill`
- `SimpleContextProvider`
- `SimpleMemory`
- `DefaultPlanner`
- `DefaultExecutionEngine`
- `DefaultReviewEngine`
- `ReferenceRuntime`
- `RuntimeKernel`
- `RuntimeRegistry`

## Canonical Lifecycle

The runtime executes:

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

## Design Constraints

- Components depend on interfaces where practical.
- Concrete implementations are replaceable.
- The Runtime Kernel handles registration, resolution, dispatch, lifecycle orchestration, and interface validation.
- No external dependencies are required.
- No runtime component calls an LLM.
- No component assumes a specific assistant product.
