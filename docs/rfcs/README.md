# RFCs

RFC stands for Request For Comments.

An RFC is a design proposal for a significant change to Harry AI OS. It is the place where contributors define the problem, compare alternatives, document tradeoffs, expose unresolved questions, and seek review before implementation begins.

Harry AI OS is a design-first project. No major implementation should happen before the relevant RFC is accepted.

## Why We Use RFCs

The project is intended to become an open-source framework, not a private prompt collection. That requires architectural discipline.

RFCs help the project:

- keep major decisions visible
- prevent accidental architecture through implementation
- make disagreement productive
- separate accepted design from experiments
- preserve historical context for future maintainers
- keep the core model-agnostic and implementation-agnostic
- make future validation possible

## When an RFC Is Required

An RFC is required for changes that affect:

- core architecture
- skill specification format
- memory model or memory lifecycle
- context assembly or context injection
- planner contracts
- graph semantics
- review process
- runtime compatibility
- assistant adapter contracts
- governance or release policy

Small documentation clarifications, typo fixes, and examples do not need an RFC unless they change the meaning of the architecture.

## RFC Lifecycle

### Draft

The RFC is being written. It may be incomplete, speculative, or intentionally unresolved.

Draft RFCs should be clear about open questions and should not be treated as accepted architecture.

### Review

The RFC is ready for structured review. Maintainers and contributors should challenge assumptions, compare alternatives, and identify compatibility risks.

Review may send an RFC back to Draft.

### Accepted

The project has accepted the design direction.

Accepted means implementation may begin, not that implementation already exists.

### Rejected

The project has decided not to adopt the proposal.

A rejected RFC should preserve the reason for rejection so future contributors do not repeat the same discussion without new evidence.

### Superseded

The RFC has been replaced by a newer RFC.

Superseded RFCs remain part of the design history.

### Implemented

The accepted design has a corresponding implementation or validation artifact.

Implemented does not mean the RFC disappears. The RFC remains the design record.

## Review Process

Review should focus on architectural quality, not personal preference.

Reviewers should ask:

- Is the problem real and clearly described?
- Does the proposal preserve model independence?
- Does the proposal preserve implementation independence?
- Does it introduce unnecessary coupling?
- Are alternatives considered fairly?
- Are open questions visible?
- Can the design be validated later?
- Does the design fit the existing architecture?
- What would break if this proposal is accepted?

## Approval Process

During early project stages, RFCs are approved by maintainers.

Before approval, an RFC should have:

- a clear problem statement
- a proposed design
- meaningful alternatives
- compatibility considerations
- unresolved questions
- a review history or summary of major objections

The project should prefer slow acceptance over shallow consensus. An RFC that exposes a hard unresolved issue is still useful even if it remains in Draft.

## RFC Numbering

RFCs use monotonically increasing numbers.

File names should use this format:

```text
RFC-0001-context-layer.md
```

Numbers are assigned when an RFC is opened, not when it is accepted.

## Status Summary

| Status | Meaning |
| --- | --- |
| Draft | Proposal is being developed |
| Review | Proposal is ready for structured feedback |
| Accepted | Design direction is approved |
| Rejected | Proposal is not adopted |
| Superseded | Proposal has been replaced |
| Implemented | Accepted design has corresponding implementation or validation |

## Index

| RFC | Title | Status |
| --- | --- | --- |
| [RFC-0001](RFC-0001-context-layer.md) | Context Layer | Draft |
| [RFC-0002](RFC-0002-langgraph-runtime.md) | Portable Graph Contract and LangGraph Runtime | Accepted |
| [RFC-0003](RFC-0003-llm-engine-components.md) | LLM Engine Components | Accepted |
| [RFC-0004](RFC-0004-codex-engine-components.md) | Codex Engine Components | Accepted |
