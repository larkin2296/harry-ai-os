# Workflow

Harry AI OS should support structured assistant work without forcing every task into a heavy process.

The workflow model is a design target for future planners, graph runtimes, skills, and review systems.

## General Flow

```text
Goal
  ↓
Context assembly
  ↓
Skill selection
  ↓
Planning
  ↓
Execution
  ↓
Review
  ↓
Learning or memory update
```

This flow is conceptual. A small task may compress several steps. A complex task may expand them into a graph with checkpoints, approvals, and retries.

## Goal Interpretation

The assistant should identify:

- what the user wants
- what constraints apply
- what success means
- what must not be done
- what information is missing

## Context Assembly

Context assembly determines which information becomes available for planning, execution, and review.

It may draw from memory, skills, repository files, conversation state, tool output, and other providers. The important architectural point is that these sources should not inject themselves invisibly.

Future context assembly should consider:

- provider scope
- relevance
- priority
- provenance
- token budget
- filtering
- compression
- memory and skill injection rules

## Memory Retrieval

Memory should be retrieved because it is relevant, not because it exists.

Future memory retrieval should consider:

- task scope
- project scope
- recency
- source reliability
- user intent
- risk of stale information

## Skill Selection

Skills should be selected by explicit trigger conditions and task fit.

A skill should help the assistant perform a specific class of work with better consistency than general reasoning alone.

## Planning

Planning should be proportional to the task.

Simple tasks may need only a brief internal plan. Complex tasks may need a visible plan, milestones, dependencies, and review checkpoints.

## Execution

Execution should follow the selected plan while staying responsive to new information.

The assistant should update the plan when reality changes.

## Review

Review should check the output against the original goal, documented constraints, project principles, and relevant quality standards.

Review is part of the workflow, not an afterthought.

## Learning

Learning should be deliberate.

Not every task should create durable memory. When memory is updated, it should have scope, provenance, and a reason to exist.
