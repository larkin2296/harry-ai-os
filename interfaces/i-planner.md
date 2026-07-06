# IPlanner

## Purpose

IPlanner defines the contract for transforming Goal, Context, Constraints, and available Capabilities into a Plan.

## Required Behavior

An IPlanner implementation MUST:

- interpret the Goal
- identify Constraints
- consume bounded Context
- consider available Capabilities
- identify required Skills when relevant
- produce an ordered Plan
- identify Review checkpoints
- identify uncertainty
- identify stop or escalation conditions

## Inputs

IPlanner may receive:

- Goal
- Constraints
- Context
- Capability metadata
- selected Skill guidance
- Provider limitations
- prior Review findings
- runtime support declarations

## Outputs

IPlanner may produce:

- Plan
- task decomposition
- Capability selections or requests
- Context requests
- Review checkpoints
- uncertainty notes
- blocked or stop condition
- Artifact expectation

## Lifecycle Obligations

IPlanner MUST preserve Plan lifecycle meanings:

- Requested
- Drafted
- Reviewed
- Accepted for execution
- Revised
- Completed
- Abandoned
- Recorded

## Non-Responsibilities

IPlanner MUST NOT:

- bypass Context assembly
- silently mutate Memory
- execute work unless it also declares IExecutionEngine support
- replace Review
- depend on a specific workflow engine

## Conformance

A runtime claiming IPlanner support MUST be able to explain how a Plan was produced, revised, accepted, rejected, or blocked.

