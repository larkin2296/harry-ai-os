# Execution Model

The Execution Model defines the canonical behavior of a conforming Harry AI OS implementation from Goal to Completion.

It is a reference behavior model, not a runtime design.

## Lifecycle Overview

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

## Stage 1: Goal

The lifecycle begins with a Goal.

A conforming implementation MUST identify:

- objective
- constraints
- expected outcome
- known risks
- missing information when visible

The Goal may originate from a user, system process, review finding, or accepted plan.

## Stage 2: Capability Discovery

The implementation discovers available Capabilities relevant to the Goal.

Discovery SHOULD consider:

- declared Capability metadata
- available Skills
- host environment limits
- runtime support level
- required Review or Memory behavior

Discovery does not execute the Capability.

## Stage 3: Skill Selection

The implementation selects Skills when documented procedural guidance is relevant.

Skill Selection MUST be traceable when it affects behavior.

Skill Selection SHOULD consider:

- trigger conditions
- task fit
- conflicts with other Skills
- required inputs
- compatibility with the host environment

Skill Selection does not replace Planning.

## Stage 4: Provider Resolution

The implementation identifies Providers that may supply candidate material.

Provider Resolution SHOULD consider:

- source scope
- freshness requirements
- authorization boundaries
- expected provenance
- cost or budget impact
- refusal behavior

Provider Resolution does not decide final Context inclusion.

## Stage 5: Context Assembly

The implementation assembles bounded Context for the next cognitive step.

Context Assembly MUST account for:

- selected Provider output
- selected Skill guidance
- relevant Memory
- Goal and Constraints
- token or budget limits
- priority
- filtering
- compression when used
- provenance

Context Assembly produces a Context package and decision record.

## Stage 6: Planning

The Planner transforms Goal, Constraints, Context, and available Capabilities into a Plan.

Planning SHOULD identify:

- work decomposition
- dependency ordering
- selected Capabilities
- Review checkpoints
- need for additional Context
- uncertainty and stop conditions

Planning does not execute work by itself unless the implementation declares a combined role.

## Stage 7: Execution

Execution carries out the accepted Plan or selected Capability in a runtime or host environment.

Execution MUST remain bounded by:

- Goal
- Constraints
- Context
- selected Capabilities
- accepted Plan
- Review checkpoints

Execution is intentionally not specified as a concrete runtime mechanism.

## Stage 8: Artifact Generation

Execution may produce Artifacts.

Artifacts MUST preserve enough metadata to support Review, including origin, relevant Context, and relationship to the Goal when applicable.

Artifact Generation may produce documents, plans, findings, context packages, memory candidates, or other reviewable outputs.

## Stage 9: Review

Review evaluates Artifacts, decisions, Plans, Context choices, or outcomes.

Review MUST evaluate against:

- Goal
- Constraints
- applicable Specification
- selected Skills
- Review criteria
- relevant evidence

Review may accept, reject, request changes, or produce Memory candidates.

## Stage 10: Memory Update

Memory Update considers whether anything from the lifecycle should become durable or reusable Memory.

Memory Update MUST NOT be automatic merely because work completed.

Memory Update SHOULD require:

- provenance
- scope
- ownership
- reason for retention
- correction or forgetting path

## Stage 11: Completion

Completion occurs when the Goal is satisfied, rejected, blocked, abandoned, or superseded.

A conforming implementation SHOULD record:

- final status
- produced Artifacts
- Review outcome
- Memory decisions
- unresolved questions

## Repetition and Branching

The lifecycle may repeat.

Examples:

- Review may request additional Context Assembly.
- Planning may return to Provider Resolution.
- Execution may produce multiple Artifacts.
- Memory Update may be skipped when no durable learning is justified.

Repeating stages MUST preserve traceability.

## Conformance Requirement

A conforming implementation MUST be able to explain where each lifecycle responsibility occurred, even if multiple stages were implemented together.

