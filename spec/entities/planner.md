# Planner

## Purpose

A Planner transforms a Goal, Context, Constraints, and available Capabilities into an ordered Plan.

The Planner structures work without owning every capability or source of information.

## Responsibilities

A Planner MUST define:

- goal interpretation method
- required inputs
- planning scope
- capability selection rules or requests
- dependency ordering
- uncertainty handling
- stop conditions
- review handoff points

## Non-Responsibilities

A Planner MUST NOT:

- redefine Context semantics
- bypass Context assembly
- silently mutate Memory
- execute work unless it also declares an execution role
- replace Review
- depend on a specific workflow engine

## Lifecycle

A Plan produced by a Planner follows this lifecycle:

1. Requested
2. Drafted
3. Reviewed when required
4. Accepted for execution
5. Revised when conditions change
6. Completed or abandoned
7. Recorded when relevant

## Inputs

A Planner MAY consume:

- Goal
- Constraints
- Context
- available Capability metadata
- selected Skills
- prior Review findings
- runtime capability declarations

## Outputs

A Planner produces:

- Plan
- task decomposition
- dependency order
- required Capability selections or requests
- additional Context requests
- Review checkpoints
- uncertainty notes

## Relationships

- Planner consumes Context.
- Planner may select Capabilities or Skills.
- Planner may request Providers through Context.
- Review may evaluate the Plan.
- Adapter may render the Plan for a host assistant.
- Runtime may execute the Plan.

## Ownership

Planner owners define planning contract, supported plan shapes, and decision trace requirements.

Runtime owners define how Plans are executed or represented.

## Examples

- A simple checklist plan for documentation work.
- A dependency-aware plan for multi-stage architecture review.
- A plan that requests additional Context before execution.

## Future Extension Points

- plan schema
- planning strategies
- approval checkpoints
- planner compatibility levels
- replanning policy
- planning trace format

