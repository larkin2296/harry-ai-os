# ISkill

## Purpose

ISkill defines the contract for documented procedural Capabilities.

## Required Behavior

An ISkill implementation MUST expose:

- metadata
- represented Capabilities
- trigger conditions
- non-trigger conditions
- constraints
- dependencies
- priority
- lifecycle state
- expected inputs
- expected outputs
- validation expectations
- compatibility notes

## Inputs

ISkill may receive:

- Goal
- Context
- Constraints
- Provider output
- selected Memory
- runtime support declarations

## Outputs

ISkill may produce:

- procedure guidance
- Context request
- expected Artifact description
- Review criteria
- Memory candidate
- compatibility warning

## Lifecycle Obligations

ISkill MUST preserve these lifecycle states:

- Proposed
- Draft
- Review
- Accepted
- Deprecated
- Superseded
- Retired

Operationally, ISkill MUST support discovery, selection, binding, application, review, and recording when used.

## Priority

Priority is a selection signal, not an authority override.

An ISkill implementation MUST NOT use priority to bypass Goal, Constraints, Context, Review, or user instruction.

## Dependencies

Dependencies may include other Skills, Capabilities, Providers, Context requirements, Review requirements, or host support.

Dependencies MUST be explicit when they affect selection or behavior.

## Non-Responsibilities

ISkill MUST NOT:

- act as hidden prompt state
- own durable Memory
- select final Context by itself
- replace the Planner
- redefine Adapter behavior

## Conformance

A runtime claiming ISkill support MUST be able to explain why a Skill was selected, skipped, considered incompatible, or superseded.

