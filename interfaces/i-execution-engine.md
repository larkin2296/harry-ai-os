# IExecutionEngine

## Purpose

IExecutionEngine defines the contract for carrying out an accepted Plan or selected Capability within a runtime or host environment.

Execution is a lifecycle stage, not a first-class Core Model entity.

## Required Behavior

An IExecutionEngine implementation MUST:

- accept only bounded work
- preserve Goal and Constraints
- use accepted Plan or declared Capability selection
- respect Context boundaries
- preserve Review checkpoints
- produce or update Artifacts when work creates observable output
- preserve execution trace sufficient for Review

## Inputs

IExecutionEngine may receive:

- Goal
- Constraints
- Context
- accepted Plan
- selected Capabilities
- selected Skills
- Review checkpoints
- Adapter output

## Outputs

IExecutionEngine may produce:

- Artifact
- execution record
- Review target
- Context request
- blocked status
- Memory candidate
- completion signal

## Lifecycle Obligations

IExecutionEngine MUST preserve these lifecycle meanings:

- Ready
- Started
- Paused
- Blocked
- Completed
- Failed
- Abandoned
- Superseded

These are behavioral states, not implementation states.

## Non-Responsibilities

IExecutionEngine MUST NOT:

- redefine entity semantics
- bypass Planner or Review when required
- mutate Memory directly
- expand Context invisibly
- hide execution decisions needed for Review

## Conformance

A runtime claiming IExecutionEngine support MUST be able to explain what was executed, under which Plan and Context, and what Artifacts or outcomes were produced.

