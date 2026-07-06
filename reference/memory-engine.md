# Memory Engine

The Memory Engine defines reference behavior for memory retrieval and update.

It does not define storage, indexing, database choice, retention mechanism, or file format.

## Purpose

Memory behavior preserves durable or reusable information while preventing hidden state from silently controlling assistant behavior.

## Retrieval Behavior

Memory retrieval may occur during Provider Resolution or Context Assembly.

A conforming Memory behavior SHOULD:

1. Receive a retrieval need or Context request.
2. Determine applicable Memory scope.
3. Retrieve candidate Memory records.
4. Evaluate freshness, provenance, confidence, and relevance.
5. Return Memory candidates to Context Assembly.

Memory retrieval MUST NOT equal Memory injection.

## Injection Behavior

Memory affects work only when selected into Context.

Memory injection SHOULD preserve:

- source
- scope
- confidence
- timestamp or version
- reason for inclusion

## Update Behavior

Memory Update occurs after Review or Completion when durable learning is justified.

A conforming Memory Update SHOULD require:

- candidate content
- source provenance
- scope
- ownership
- retention reason
- conflict check
- correction path
- forgetting path

## What Should Become Memory

Potential Memory candidates include:

- accepted project decisions
- recurring workflow knowledge
- durable user or organization preferences
- reviewed lessons from repeated failures
- accepted specification interpretations

## What Should Not Become Memory

Memory SHOULD NOT store:

- incidental task details
- unreviewed speculation
- stale temporary context
- sensitive information without explicit policy
- information that lacks scope or provenance

## Review Relationship

Review may recommend Memory updates.

Memory Update must decide whether the recommendation becomes durable Memory.

## Completion Relationship

Completion SHOULD record whether Memory was updated, skipped, rejected, or deferred.

