# IReviewEngine

## Purpose

IReviewEngine defines the contract for evaluating Artifacts, decisions, Plans, Context choices, or outcomes.

## Required Behavior

An IReviewEngine implementation MUST:

- identify review target
- identify criteria
- inspect evidence
- evaluate against Goal and Constraints
- evaluate against applicable Specification
- produce findings
- identify risks
- recommend outcome
- preserve review trace

## Inputs

IReviewEngine may receive:

- Goal
- Constraints
- Specification
- Context
- Plan
- Artifact
- Capability output
- Memory record
- Provider provenance
- prior findings

## Outputs

IReviewEngine may produce:

- findings
- severity or priority
- acceptance decision
- change request
- rejection
- blocked status
- Memory candidate
- specification concern

## Lifecycle Obligations

IReviewEngine MUST preserve Review lifecycle meanings:

- Requested
- Scoped
- Performed
- Findings produced
- Addressed
- Accepted or rejected
- Recorded
- Reopened

## Non-Responsibilities

IReviewEngine MUST NOT:

- silently mutate reviewed objects
- write durable Memory without IMemory behavior
- replace the Planner
- hide evidence
- create implementation requirements outside accepted specifications

## Conformance

A runtime claiming IReviewEngine support MUST be able to explain review criteria, evidence, findings, and outcome.

