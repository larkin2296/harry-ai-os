# IMemory

## Purpose

IMemory defines the contract for durable or reusable information that may influence future Context.

## Required Behavior

An IMemory implementation MUST:

- preserve scope
- preserve provenance
- support retrieval as candidate material
- support explicit update behavior
- support correction
- support forgetting or retirement
- distinguish retrieval from injection
- expose confidence or status when available

## Inputs

IMemory may receive:

- retrieval request
- Context request
- Memory candidate
- Review finding
- correction request
- forgetting request
- scope constraints

## Outputs

IMemory may produce:

- Memory candidates
- provenance metadata
- confidence metadata
- update decision
- correction record
- forgetting record
- refusal response

## Lifecycle Obligations

IMemory MUST preserve these lifecycle meanings:

- Candidate
- Proposed
- Accepted
- Retrieved
- Injected into Context
- Reviewed
- Updated
- Corrected
- Deprecated
- Forgotten

## Non-Responsibilities

IMemory MUST NOT:

- inject itself into behavior without Context selection
- override current evidence without Review
- store unsourced durable information
- hide update or forgetting decisions
- replace Context

## Conformance

A runtime claiming IMemory support MUST be able to explain why Memory was retrieved, injected, updated, corrected, forgotten, or rejected.

