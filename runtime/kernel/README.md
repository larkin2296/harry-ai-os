# Runtime Kernel

The Runtime Kernel is the canonical execution core shared by future runtime implementations.

It is responsible for orchestration, registration, resolution, dispatch, and interface validation. It does not implement model calls, LangGraph, provider behavior, memory storage, planning algorithms, or review policy.

## Modules

```text
runtime/kernel/
├── runtime.py      # RuntimeKernel orchestration
├── registry.py     # Entity and component registration
├── resolver.py     # Capability, dependency, provider, and context resolution
├── dispatcher.py   # Interface dispatch boundary
├── executor.py     # Execution dispatch, artifact collection, review, memory update
└── lifecycle.py    # Kernel lifecycle stages
```

## Kernel Lifecycle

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
Execution Dispatch
  ↓
Artifact Collection
  ↓
Review
  ↓
Memory Update
  ↓
Completion
```

## Consumers

- `runtime/core/engine.py`: the reference runtime runs the kernel lifecycle directly.
- `runtimes/langgraph/`: the LangGraph runtime wraps the kernel components in graph nodes and must stay in parity with the kernel lifecycle.

## Boundaries

The kernel depends on runtime interfaces and models. Default implementations live outside the kernel and remain replaceable.

The kernel must not:

- call LLMs
- implement LangGraph
- implement provider internals
- implement memory storage
- implement planning algorithms
- hardcode concrete runtime components

