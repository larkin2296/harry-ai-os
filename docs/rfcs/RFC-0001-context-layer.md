# RFC-0001: Context Layer

Status: Draft

## Summary

This RFC proposes a Context Layer for Harry AI OS.

The Context Layer would define how an assistant gathers, prioritizes, filters, compresses, and injects task-relevant context before planning and execution.

After Phase 2.5, the Foundation Specification defines Context as a canonical entity. This RFC no longer proposes the existence of Context itself. It proposes the architectural boundary around Context assembly and provider composition.

This RFC does not propose an implementation. It does not choose LangGraph, a vector database, a prompt format, a memory backend, or an assistant-specific context mechanism.

## Motivation

The current architecture names Skills, Memory, Planner, Graph, Review, and Adapters. That is a good start, but it leaves an important boundary underdefined: how does information become usable context for an assistant?

Without a Context Layer, several risks appear:

- Memory may inject directly into prompts without reviewable selection rules.
- Skills may carry their own context loading conventions.
- Planners may become responsible for every retrieval and compression decision.
- Assistant adapters may each invent incompatible prompt assembly behavior.
- Token budget decisions may become hidden implementation details.
- Review may be unable to explain why certain context was used or omitted.

The Context Layer is proposed to prevent context assembly from becoming accidental architecture.

## Architectural Challenge

The strongest argument against adding a Context Layer is that it may become a vague bucket for everything.

If the Context Layer owns too much, it could blur the responsibilities of Memory, Skills, Planner, and Review. It could become another name for prompt construction, which would weaken the project.

The RFC therefore proposes a narrow interpretation:

The Context Layer should not decide what the assistant should do. It should decide what information is eligible, relevant, prioritized, and representable for the next cognitive step.

If that boundary cannot be kept clear, the project should reject or revise this abstraction.

## Problem Statement

Harry AI OS needs a portable way to answer:

- What information is relevant to the current task?
- Which sources are allowed to provide context?
- How should conflicting context be handled?
- How should context fit within a token budget?
- Which context should be injected automatically?
- Which context should require explicit selection?
- How can review explain context choices?
- How can different assistants receive equivalent context despite different interfaces?

These questions are currently implied, but not owned.

## What Is Context?

Context is task-relevant information made available to an assistant for a specific cognitive step.

Context may include:

- user goal and constraints
- current conversation state
- repository documentation
- local files or search results
- retrieved memory
- selected skills
- tool outputs
- prior plans
- review findings
- runtime state
- external facts, when allowed and sourced

Context is not the same as memory. Memory is one possible source of context.

Context is not the same as a prompt. A prompt is one possible representation of selected context.

Context is not the same as planning. Planning uses context but should not silently define all context selection rules.

## Providers and Context Provider Role

A Provider is a canonical entity defined by the Foundation Specification. A Context Provider is not a separate entity; it is a Provider acting in the role of supplying candidate Context material.

Possible Provider roles include:

- user input provider
- conversation provider
- repository provider
- documentation provider
- memory provider
- skill provider
- tool output provider
- review provider
- external source provider
- runtime state provider

Providers acting in a Context role should eventually declare:

- what kind of context they provide
- retrieval conditions
- scope
- provenance
- freshness expectations
- trust level
- cost or token impact
- privacy or safety constraints
- compatibility notes

## Provider Composition

The Context Layer should compose providers without hard-coding one retrieval strategy.

Possible composition models:

- ordered providers
- priority-based providers
- query-based retrieval
- graph-based context assembly
- policy-based inclusion and exclusion
- human-selected context bundles

The RFC does not choose one composition model yet.

Open question: should provider composition be declarative, runtime-driven, or planner-driven?

## Token Budget

Token budget is not just a model limit. It is an architectural constraint.

The Context Layer should eventually account for:

- total available context window
- reserved space for assistant reasoning and output
- required instructions or policies
- task-specific artifacts
- memory and skill material
- compression cost
- uncertainty caused by different tokenizer behavior across models

Open question: should token budget be expressed in tokens, abstract cost units, or both?

## Context Priority

Not all context has equal value.

Potential priority factors:

- direct relevance to the current goal
- user-provided constraints
- project-level authority
- recency
- source reliability
- risk of omission
- risk of over-inclusion
- required skill instructions
- review or safety requirements

Open question: should priority be computed by providers, by the Context Layer, by the Planner, or by a combination?

## Context Filtering

Filtering removes candidate context that should not be included.

Filtering may consider:

- irrelevance
- staleness
- privacy boundaries
- duplication
- contradiction
- low confidence
- assistant-specific incompatibility
- token budget pressure

Filtering must be explainable. A future review layer should be able to inspect why important context was excluded.

## Context Compression

Compression transforms context into a smaller representation.

Compression may include:

- summaries
- extracted facts
- ranked snippets
- structured records
- citations or provenance links
- lossy task-focused reductions

Compression is dangerous when it hides uncertainty. A compressed context item should preserve enough provenance for review.

Open question: when should compression be allowed, and when must original source material remain available?

## Memory Injection

Memory injection is the act of placing selected memory into the working context for a task.

The Context Layer should not treat memory as automatically authoritative.

Memory injection should consider:

- scope match
- freshness
- provenance
- confidence
- user consent or project policy
- conflict with current task evidence
- risk of stale behavior

Open question: should memory be injected as prose, structured records, citations, or provider-specific objects?

## Skill Injection

Skill injection is the act of placing selected skill guidance into the working context.

Skill injection should consider:

- trigger match
- skill version
- task fit
- required inputs
- conflicts with other skills
- host assistant limitations
- token budget impact

The Context Layer should not decide whether a skill succeeds. It should make the relevant skill guidance available in a controlled way.

Open question: should skill selection belong to the Planner, the Context Layer, or a separate capability registry?

## Relationship to Planner

The Planner should decide how work proceeds.

The Context Layer should decide what information is available for planning and later execution steps.

However, the boundary is not fully settled. Some planners may need to request additional context as they decompose a task.

Open question: should the Planner be allowed to call Context Providers directly, or only request context through the Context Layer?

## Relationship to Review

Review should be able to inspect context decisions.

Future review checks may ask:

- Was required context missing?
- Was irrelevant context over-included?
- Was stale memory injected?
- Was a skill injected without a valid trigger?
- Was compressed context faithful to source material?
- Was the token budget used responsibly?

This suggests the Context Layer should produce traceable context metadata, even if the exact format is not yet defined.

## Extensibility

The Context Layer should support new providers without requiring changes to the core architecture.

Future extensions may include:

- domain-specific knowledge providers
- organization policy providers
- codebase index providers
- design artifact providers
- external research providers
- user-controlled memory providers
- runtime-specific context adapters

Provider interfaces must remain model-agnostic and implementation-agnostic.

## Alternatives Considered

### Keep Context Inside Memory

This is too narrow. Memory is only one source of context.

Repository files, skill instructions, tool output, and review findings also become context but are not memory.

### Keep Context Inside Planner

This makes the Planner too powerful and too hard to test. It would mix task decomposition with retrieval, filtering, compression, and injection policy.

Some coordination with the Planner is necessary, but the responsibilities should not fully collapse.

### Keep Context Inside Assistant Adapters

This would preserve short-term flexibility but break portability. Each assistant would assemble context differently, weakening the operating-system goal.

### Use Prompt Assembly Instead

Prompt assembly is a representation problem. Context is an architectural problem.

The project should define context independently from how a given assistant receives it.

## Compatibility Considerations

The Context Layer must work across assistants with very different capabilities:

- assistants with small or large context windows
- assistants that support file attachments
- assistants that support tool calls
- assistants that support structured messages
- assistants that only accept text
- assistants with different memory mechanisms

This argues for a portable context model with adapter-specific rendering.

## Open Questions

- Is "Context Layer" the right name, or should this be "Context Assembly" or "Context Manager"?
- What is the minimal provider contract?
- Should context be represented as structured objects before rendering?
- How should token budget be normalized across models?
- How should context priority be tested?
- Can a provider refuse to provide context for privacy or policy reasons?
- How should conflicting context be represented?
- What must be logged for review without leaking sensitive information?
- Should Context Layer be required for every runtime, or only for higher compatibility levels?
- How does Context Layer interact with future graph execution?

## Current Recommendation

Adopt Context Layer as a Draft architectural concept, not as an accepted implementation target.

The project should continue discussing whether the boundary is clear enough. If accepted later, the next RFC should define a minimal provider contract and context metadata model.
