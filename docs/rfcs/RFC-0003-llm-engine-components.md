# RFC-0003: LLM Engine Components

Status: Accepted

## Summary

This RFC introduces the first LLM-backed engine components for Harry AI OS.

The components implement existing runtime interfaces:

- `IPlanner`
- `IExecutionEngine`
- `IReviewEngine`

They are replaceable components, not runtimes. They can be used by the Reference Runtime, the LangGraph Runtime, and future runtimes without changing kernel, model, interface, or runtime semantics.

## Motivation

Phases 1 through 6 established the architecture, specification, reference model, reference interfaces, reference runtime, runtime kernel, graph contract, and LangGraph runtime without any component calling an LLM.

That separation was intentional. The next architectural question is whether intelligence can enter the system without entering orchestration.

This RFC validates that boundary by introducing LLM-backed components while keeping runtimes provider-agnostic.

## Design

The design introduces:

- a provider-neutral `ChatClient` protocol
- shared prompt builders
- shared response parsing
- shared LLM-backed implementations of planner, execution, and review components
- thin provider adapters for model SDKs

The shared components depend only on `ChatClient` and the existing runtime interfaces.

## Boundaries

LLM-backed components must not:

- modify the Runtime Kernel
- modify core models
- modify reference interfaces
- modify runtime lifecycle semantics
- become required dependencies of the reference runtime
- introduce provider code outside `engines/`

LLM SDKs must be optional extras.

## Provider Boundary

Provider-specific logic belongs only in thin client adapters.

The first adapter is Anthropic Claude. It supplies text completion behavior to the shared engine components through `ChatClient`.

## Verification

Verification requires:

- deterministic tests using fake chat clients
- response parsing tests for JSON extraction
- stubbed SDK client tests without network access
- integration tests showing the same LLM-backed components work in both Reference Runtime and LangGraph Runtime
- examples gated by API key environment variables

## Compatibility

This RFC does not change the Foundation Specification, Reference Model, Reference Interfaces, Runtime Kernel, Reference Runtime, or LangGraph Runtime.

The components are consumers of the existing architecture.

## Decision

Accepted. LLM-backed planner, execution, and review components may be implemented under `engines/` as optional replaceable components.

