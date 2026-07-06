# ICapability

## Purpose

ICapability defines the contract for exposing possible behavior to a conforming runtime.

## Required Behavior

An ICapability implementation MUST:

- declare the behavior it represents
- declare applicability conditions
- declare required inputs
- declare possible outputs
- declare constraints
- declare review expectations
- support discovery
- support traceable selection

## Inputs

ICapability may receive:

- Goal
- Constraints
- Context
- selected Memory
- Provider metadata
- Review findings

## Outputs

ICapability may produce:

- Artifact
- Context request
- Review target
- Memory candidate
- decision record

## Lifecycle Obligations

ICapability MUST support these lifecycle meanings:

- Declared
- Discovered
- Selected
- Bound
- Applied
- Reviewed
- Recorded

## Non-Responsibilities

ICapability MUST NOT:

- define runtime mechanics
- bypass Context assembly
- mutate Memory directly
- bypass Review
- depend on a specific model or host assistant

## Conformance

A runtime claiming ICapability support MUST be able to explain why a Capability was discovered, selected, applied, skipped, or rejected.

