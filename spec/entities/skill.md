# Skill

## Purpose

A Skill is a documented Capability that provides task-specific procedure, constraints, expectations, or evaluation guidance.

Skills make reusable assistant behavior explicit and reviewable.

## Responsibilities

A Skill MUST define:

- metadata
- purpose
- represented Capabilities
- trigger conditions
- when not to use it
- required inputs
- expected outputs
- procedure or guidance
- constraints
- dependencies
- priority
- lifecycle state
- validation expectations
- compatibility notes

## Metadata

Skill metadata MUST identify:

- name or stable identifier
- lifecycle state
- owner or maintainer
- represented Capabilities
- compatibility expectations
- version or revision when applicable
- deprecation or supersession status when applicable

Skill metadata SHOULD be sufficient for discovery and review without loading the full Skill body.

## Capabilities

A Skill MUST declare the Capabilities it represents or supports.

A Skill MAY support more than one Capability, but it SHOULD remain small enough to review independently.

If a Skill claims a Capability, the Skill must describe how its guidance contributes to that Capability.

## Constraints

Skill constraints define boundaries on when and how the Skill may influence behavior.

Constraints MAY include:

- task scope
- host compatibility
- required Context
- safety or privacy limits
- Review requirements
- unsupported use cases

Constraints MUST NOT be hidden inside procedure text when they affect selection or behavior.

## Dependencies

A Skill MAY depend on:

- other Skills
- Capabilities
- Providers
- Context requirements
- Memory availability
- Review checks
- host or runtime support

Dependencies MUST be explicit when missing dependencies change selection, behavior, or expected output.

## Priority

Priority is a selection signal used when multiple Skills may apply.

Priority MUST NOT override:

- user instruction
- Goal
- Constraints
- Context relevance
- Review requirements
- Specification principles

Priority SHOULD be explainable when it affects Skill selection.

## Non-Responsibilities

A Skill MUST NOT:

- act as unstructured hidden instruction state
- own durable Memory
- decide final Context inclusion by itself
- replace the Planner
- redefine Adapter behavior
- require a specific model or runtime

## Lifecycle

A Skill follows both design lifecycle and operational lifecycle:

- Proposed
- Draft
- Review
- Accepted
- Deprecated
- Superseded
- Retired

Operationally, a Skill may be discovered, selected, bound to a task, applied, reviewed, and recorded.

## Inputs

A Skill MAY require:

- Goal
- Context
- Constraints
- relevant Memory
- Provider output
- host capability metadata

## Outputs

A Skill MAY produce:

- procedure guidance
- expected artifact shape
- validation criteria
- Context requests
- Review targets
- Memory candidates

## Relationships

- Skill is a specialization of Capability.
- Skill guidance may be included in Context.
- Provider may expose available Skills.
- Planner may select Skills.
- Review may evaluate Skill selection and application.
- Adapter may render Skill guidance for a host environment.

## Ownership

Skill maintainers own the Skill contract, examples, version history, and compatibility notes.

Runtime implementations own how accepted Skill contracts are represented to a host assistant.

## Examples

- A skill for reviewing architecture documents.
- A skill for producing spreadsheet artifacts.
- A skill for inspecting GitHub pull request feedback.

These examples identify categories only.

## Future Extension Points

- skill metadata format
- skill versioning
- skill dependency model
- skill conflict resolution
- skill validation fixtures
- skill registry
