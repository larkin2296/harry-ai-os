# RFC-0004: Codex Engine Components

Status: Accepted

## Summary

This RFC introduces OpenAI-backed engine components for Harry AI OS.

The Codex engine components reuse the provider-neutral engine layer introduced by RFC-0003. Only the OpenAI chat client adapter is provider-specific.

## Motivation

RFC-0003 proves that LLM-backed intelligence can live in replaceable engine components instead of runtimes.

RFC-0004 tests a second provider against the same shared component layer. If the OpenAI implementation only requires a thin `ChatClient` adapter, the architecture preserves provider independence.

## Design

The Codex implementation adds:

- `OpenAIChatClient`
- `CodexPlanner`
- `CodexExecutionEngine`
- `CodexReviewEngine`
- an API-key-gated example
- stubbed client tests

The planner, execution engine, review engine, prompt builders, and response parser are reused from `engines/common/`.

## Boundaries

The Codex implementation must not:

- modify the Runtime Kernel
- modify core models
- modify reference interfaces
- modify reference or LangGraph runtime lifecycle behavior
- duplicate common prompt or parse logic
- make OpenAI a required dependency of the core package

## Verification

Verification requires:

- the shared fake-client tests from RFC-0003
- a stubbed OpenAI client test without network access
- a real API example gated by `OPENAI_API_KEY`

## Compatibility

This RFC does not change runtime semantics. It adds an optional provider adapter and factories.

## Decision

Accepted. OpenAI-backed components may be implemented under `engines/codex/` as optional replaceable engine components.

