# Principles

Harry AI OS should be guided by durable design principles.

## Extensible

The architecture should make it straightforward to add new skills, memory types, planners, graph runtimes, review checks, and assistant adapters.

Extensibility should come from clear contracts, not from vague openness.

## Model-Agnostic

The core system should not depend on one model, provider, or assistant product.

Assistant-specific behavior should be isolated in adapters, examples, or compatibility notes.

## Implementation-Agnostic

The core architecture should not require one workflow engine, memory database, vector store, file format, or orchestration library.

LangGraph may become a supported runtime, but it should not define the project.

## Docs First

Every significant feature should begin as documentation.

Design documents should clarify the problem, contract, constraints, and validation strategy before code is added.

Major architecture changes should move through the RFC process before implementation begins.

## Testable

Capabilities should be independently verifiable.

A skill should be testable. A memory rule should be testable. A planner behavior should be testable. A review check should be testable.

The project should avoid designs that only work as long, unstructured prompts.

## Auditable

Important assistant behavior should be inspectable.

The project should prefer visible reasoning structures, explicit provenance, clear versioning, and reviewable artifacts.

## Portable

The same cognitive layer should be usable across assistants and runtimes.

Portability is a core requirement, not a future bonus.
