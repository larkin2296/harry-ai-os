# Artifact Model

The Artifact Model defines reference behavior for produced or inspected objects.

It does not define file formats, storage layout, serialization, or APIs.

## Purpose

Artifacts make work reviewable.

An Artifact may be produced by Planning, Execution, Review, Context Assembly, or Memory Update.

## Artifact Categories

Artifacts may include:

- Plan
- Context package
- Review finding set
- generated document
- specification update
- Memory candidate
- completion record
- adapter transformation report

These categories describe behavior, not storage formats.

## Reference Behavior

A conforming implementation SHOULD treat an Artifact as:

- attributable to a Goal or lifecycle stage
- bounded in scope
- linked to relevant Context when applicable
- reviewable
- traceable to source decisions
- eligible for acceptance, rejection, revision, or archival

## Artifact Generation

Artifact Generation occurs after or during Execution.

Generated Artifacts SHOULD preserve:

- origin
- purpose
- relationship to Goal
- relevant Constraints
- relevant Context
- producing Capability or Plan when applicable
- Review status when available

## Artifact Review

Artifacts SHOULD be reviewable against:

- Goal
- Constraints
- selected Skills
- Specification
- source evidence
- expected outcome

Review may accept, reject, request changes, or identify Memory candidates from an Artifact.

## Artifact and Memory

An Artifact is not Memory by default.

An Artifact may become Memory only through explicit Memory Update behavior.

## Artifact and Adapter

Adapters may transform Artifacts for host environments.

Adapter transformations SHOULD preserve artifact meaning and SHOULD report fidelity limitations when transformation is lossy.

## Completion Relationship

Completion SHOULD identify final Artifacts and their Review status.

