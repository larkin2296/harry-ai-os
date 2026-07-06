# Memory

Memory is persistent or reusable context that can influence future assistant behavior.

In Harry AI OS, memory must be explicit, scoped, sourced, and correctable.

## Why Memory Matters

Without memory, assistants repeat context gathering and lose important decisions. With unsafe memory, assistants preserve stale, private, irrelevant, or incorrect information.

The project should make memory useful without making it mysterious.

## Memory Types

Future memory specifications may include:

- **profile memory** for durable user or organization preferences
- **project memory** for repository-specific decisions and conventions
- **episodic memory** for summaries of prior sessions
- **semantic memory** for reusable knowledge extracted from repeated work
- **procedural memory** for learned workflows

## Memory Requirements

A memory item should eventually define:

- content
- scope
- source
- timestamp
- confidence
- owner or subject
- retrieval conditions
- update policy
- forgetting policy

## Provenance

Memory without provenance is hard to trust.

The system should be able to explain where a memory came from and why it was considered relevant to the current task.

## Retrieval

Retrieval should be selective.

A future memory layer should prefer a small set of relevant memories over a large pile of loosely related context.

## Correction and Forgetting

Memory must support correction and removal.

Open-source users and teams need confidence that incorrect or outdated memory can be changed without editing hidden model state.

