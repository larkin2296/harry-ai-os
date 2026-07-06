# LangGraph Runtime

The LangGraph runtime is the first graph-backed runtime implementation of Harry AI OS.

It maps the portable graph contract ([graph/README.md](../../graph/README.md)) onto LangGraph. The design decision is recorded in [RFC-0002](../../docs/rfcs/RFC-0002-langgraph-runtime.md).

## What It Does

- Expresses the canonical lifecycle as a compiled LangGraph `StateGraph` with one node per kernel stage.
- Delegates every stage to the Runtime Kernel components (`RuntimeRegistry`, `KernelResolver`, `KernelDispatcher`, `KernelExecutor`). Nodes contain no lifecycle logic of their own.
- Mirrors the `ReferenceRuntime` constructor, so the same skills, providers, memory, planner, execution engine, and review engine plug into either runtime unchanged.
- Produces the same `Completion` structure and the same trace stage sequence as the Runtime Kernel. Parity is verified in `tests/test_langgraph_runtime.py`.

## What It Does Not Do

- It does not call an LLM or any model provider. Orchestration and intelligence are separate layers; LLM-backed components arrive as `IPlanner` / `IExecutionEngine` / `IReviewEngine` implementations in later milestones.
- It does not implement provider internals, memory storage, planning algorithms, or review policy.
- It does not modify the Runtime Kernel, the reference interfaces, or the core models.

## Modules

```text
runtimes/langgraph/
├── state.py      # LifecycleState shared by all nodes
├── nodes.py      # Stage handlers delegating to kernel components
├── graph.py      # StateGraph construction from KERNEL_LIFECYCLE
└── runtime.py    # LangGraphRuntime entry point
```

## Installation

LangGraph is an optional dependency and never required by the reference runtime:

```bash
pip install -e ".[langgraph]"
```

## Usage

```python
from runtime.models import Goal
from runtimes.langgraph import LangGraphRuntime

runtime = LangGraphRuntime(skills=[...], providers=[...])
completion = runtime.run(Goal(objective="..."))
```
