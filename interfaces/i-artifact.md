# IArtifact

## Purpose

IArtifact defines the contract for produced or inspected objects.

Artifacts make work observable, reviewable, and traceable.

## Required Behavior

An IArtifact implementation MUST:

- declare purpose
- declare scope
- preserve origin
- preserve relationship to Goal when applicable
- preserve producing lifecycle stage when applicable
- preserve relevant Context or provenance when applicable
- expose Review status when available

## Inputs

IArtifact may originate from:

- Planning
- Context assembly
- Execution
- Review
- Memory update
- Adapter transformation

## Outputs

IArtifact may become:

- Review target
- completion evidence
- Memory candidate
- future Context candidate
- supersession record

## Lifecycle Obligations

IArtifact MUST preserve these lifecycle meanings:

- Proposed
- Generated
- Identified
- Scoped
- Reviewed
- Accepted
- Revised
- Rejected
- Superseded
- Recorded

## Non-Responsibilities

IArtifact MUST NOT:

- become Memory automatically
- hide its origin
- redefine Context
- replace Review
- require a specific file format
- require a specific storage mechanism

## Conformance

A runtime claiming IArtifact support MUST be able to explain where an Artifact came from, what it is for, what reviewed it, and whether it is accepted, rejected, revised, or recorded.

