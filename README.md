# Harry AI OS

Harry AI OS is an open-source architecture for a reusable cognitive layer that can be shared across AI assistants.

It is not a prompt collection. It is not an agent framework. It is a model-agnostic operating layer for assistants such as Codex, Claude Code, ChatGPT, Cursor, Gemini CLI, and future tools that do not exist yet.

The project exists to make AI assistants more consistent, inspectable, extensible, and testable by separating reusable cognitive capabilities from any single model, product, runtime, or workflow engine.

## Vision

Modern AI assistants are powerful, but their behavior is often scattered across hidden prompts, local habits, product-specific features, and undocumented workflows. The same user or team can receive different planning quality, review discipline, memory behavior, and engineering judgment depending on which assistant they use that day.

Harry AI OS aims to define a portable cognitive operating system for AI assistants:

- shared skills that can be reused across tools
- memory that is explicit, auditable, and scoped
- context assembly that is budgeted, prioritized, filtered, and reviewable
- planning that is structured without becoming rigid
- review that catches risks before output is accepted
- architecture that allows multiple implementations
- principles that keep assistants aligned with high-quality work

The long-term goal is to let any compatible assistant load the same cognitive layer and collaborate with the same standards.

## Goals

- Define assistant behavior as durable project architecture, not scattered prompts.
- Keep the core model-agnostic and implementation-agnostic.
- Treat documentation as the source of truth before implementation.
- Require major architectural changes to go through RFC review before implementation.
- Make skills, memory, planners, graph operations, and review flows independently testable.
- Support multiple host assistants without giving any one host special status.
- Support multiple runtimes, including LangGraph, without making any runtime mandatory.
- Encourage an open-source contribution model with clear conventions.

## Non-Goals

- This repository is not a library of personal prompts.
- This repository is not a wrapper around Claude, Codex, ChatGPT, Cursor, or Gemini.
- This repository is not a LangGraph project, although LangGraph may become one supported runtime.
- This repository does not assume one memory database, vector store, agent protocol, or workflow engine.

## Philosophy

Harry AI OS starts from a simple belief: assistant quality should be designed as a system, not improvised as a prompt.

Good assistants need more than instructions. They need reusable capabilities, memory boundaries, planning habits, review standards, and a way to learn from work without becoming opaque or overfit to one person.

The architecture therefore favors:

- contracts over implementations
- explicit behavior over hidden magic
- small verifiable capabilities over monolithic prompts
- replaceable adapters over vendor lock-in
- documentation before code
- review before trust

## Why This Project Exists

Every serious AI-assisted workflow eventually recreates the same missing pieces:

- How should the assistant decide what context matters?
- How should context be assembled without becoming hidden prompt glue?
- How should it remember without leaking irrelevant history?
- How should it plan without becoming bureaucratic?
- How should skills be written, tested, versioned, and reused?
- How should one assistant hand work to another?
- How should a team review AI-generated reasoning and output?
- How can behavior survive when the user switches tools?

Harry AI OS exists to answer those questions at the architecture level.

The project should make assistant behavior portable in the same way operating systems make applications portable: by defining stable interfaces, conventions, and responsibilities beneath many possible implementations.

## Core Concepts

- **Capability** is a discoverable unit of possible behavior that can be selected, composed, constrained, and reviewed.
- **Skills** are reusable capability modules that describe when and how an assistant should perform specialized work.
- **Providers** are explicit source boundaries for candidate information, metadata, or capability descriptions.
- **Memory** is structured, scoped context that can be retrieved, validated, updated, and forgotten.
- **Context Layer** is the proposed boundary for composing provider output into relevant, prioritized, filtered, and budgeted task context.
- **Planner** is the decision layer that turns goals, constraints, context, and available capabilities into an executable path.
- **Artifacts** are produced or inspected objects that can be traced, reviewed, accepted, revised, rejected, recorded, or considered for memory update.
- **Review** is the quality layer that checks outputs against requirements, risks, tests, and principles.
- **Adapters** connect the core concepts to assistants, models, tools, and workflow engines.

Graph-based orchestration remains a future specification area, not a Phase 2.5 foundation entity.

## Repository Structure

```text
.
├── docs/              # Design documents and conceptual guides
│   └── rfcs/          # Request For Comments design proposals
├── spec/              # Canonical Foundation Specification
├── reference/         # Canonical reference behavior model
├── interfaces/        # Language-agnostic runtime interface contracts
├── runtime/           # Minimal framework-independent Python reference runtime
├── runtimes/          # Graph-backed runtime implementations (LangGraph)
├── engines/           # Optional intelligent engine components
├── app/               # FastAPI backend for the web application
├── frontend/          # React + Vite single-page web UI
├── skills/            # Future skill specifications and examples
├── memory/            # Future memory schemas, policies, and examples
├── graph/             # Portable graph contract for graph-backed runtimes
├── examples/          # Usage examples and reference scenarios
├── scripts/           # Future project maintenance scripts
├── tests/             # Validation and conformance tests
├── AGENTS.md          # Collaboration principles for AI assistants
├── ARCHITECTURE.md    # System architecture
├── CONTRIBUTING.md    # Contribution guide
└── ROADMAP.md         # Milestone plan
```

## Roadmap

- **M1: Project Design** - establish the vision, architecture, principles, roadmap, and contribution conventions.
- **M2: Architecture and RFC Process** - establish RFC governance and begin core specification proposals such as the Context Layer.
- **M2.5: Foundation Specification** - define canonical vocabulary, entity contracts, relationships, lifecycles, and immutable principles.
- **M3: Reference Model** - define canonical behavior for execution lifecycle, context building, planning, review, memory, providers, and artifacts.
- **M4: Reference Interfaces** - define language-agnostic runtime contracts for capabilities, skills, context providers, memory, planning, review, execution, and artifacts.
- **M5: Reference Runtime** - implement a minimal framework-independent Python runtime without LangGraph or LLM provider dependencies.
- **M6: LangGraph Runtime** - implement the first graph-backed runtime on the portable graph contract, reusing the Runtime Kernel, with parity tests.
- **M7: Claude Runtime** - implement LLM-backed planner, execution, and review components against the Claude API as replaceable engine components.
- **M8: Codex Runtime** - implement the same engine components against a second model provider to prove provider independence.
- **M9: Assistant Adapters** - add adapters for selected host assistants and tools.
- **M10: Ecosystem and Governance** - mature the project for community extension, versioning, compatibility, and governance.

## Specification

The canonical system definition lives in [spec/](spec/). Documentation explains the system; the specification defines the system.

The Reference Model lives in [reference/](reference/). Reference Interfaces live in [interfaces/](interfaces/). Future implementations must conform to the specification and supported interfaces or clearly declare non-conformance.

## Runtime

The first Reference Runtime lives in [runtime/](runtime/).

It is intentionally minimal and framework-independent. It implements the canonical lifecycle with replaceable Python components and does not depend on LangGraph, external orchestration libraries, or an LLM provider.

The Runtime Kernel lives in [runtime/kernel/](runtime/kernel/). It is the canonical execution core for registration, discovery, dependency resolution, lifecycle orchestration, dispatch, and interface validation.

The first graph-backed runtime lives in [runtimes/langgraph/](runtimes/langgraph/). It maps the portable graph contract in [graph/](graph/) onto LangGraph while delegating all lifecycle behavior to the Runtime Kernel. LangGraph is an optional dependency:

```bash
pip install -e ".[langgraph,dev]"
pytest
```

## Current Status

The project now has architecture, specification, reference behavior, reference interfaces, a minimal reference runtime, a portable graph contract, a LangGraph runtime, and optional LLM-backed engine components for Claude and Codex/OpenAI.

There is still no required LLM provider dependency, production runtime, generated code, or assistant adapter. LLM-backed engine components live behind optional extras and remain replaceable components.

## LLM Engine Components

Optional LLM-backed components live in [engines/](engines/). They implement the same planner, execution, and review interfaces used by the reference and LangGraph runtimes.

Install optional Claude support with:

```bash
pip install -e ".[claude,dev]"
```

Install optional Codex/OpenAI support with:

```bash
pip install -e ".[codex,dev]"
```

The base runtime remains dependency-free.

## Web Application

A browser UI lets users configure API keys, choose a runtime and engine, run a goal, and inspect the full lifecycle result without touching Python or the shell. It is a FastAPI backend ([app/](app/)) plus a React + Vite single-page frontend ([frontend/](frontend/)).

Install every Python dependency the app needs with the `app` extra, build the frontend once, then launch:

```bash
pip install -e ".[app,dev]"
nvm use                 # uses Node 20+ from .nvmrc; Node 22 is also supported
cd frontend && npm install && npm run build && cd ..
python -m app            # serves the UI and API at http://127.0.0.1:8000
```

For frontend development, run the backend and the Vite dev server separately (the dev server proxies `/api` to the backend, so there is no CORS to configure):

```bash
uvicorn app.server:app --reload      # terminal 1
cd frontend && npm run dev           # terminal 2
```

API keys entered in the UI are stored in a gitignored local file (`.harry-ai-os/config.json`, `0600` permissions) and are never returned to the browser. The `default` engine needs no key and runs a fully deterministic lifecycle; the `claude` and `codex` engines require their respective keys.
