# Context Builder

The Context Builder is the reference behavior for assembling Context.

It is not a required class, service, API, prompt, or runtime component. It is the canonical behavior an implementation must preserve when it builds Context.

## Purpose

The Context Builder turns candidate material into bounded Context for a specific cognitive step.

## Inputs

The Context Builder may consider:

- Goal
- Constraints
- selected Skills
- Provider outputs
- retrieved Memory
- prior Review findings
- runtime state
- budget limits
- host environment limitations

## Reference Behavior

A conforming Context Builder SHOULD perform these behaviors:

1. Collect candidate material from eligible sources.
2. Normalize candidate material for comparison.
3. Rank candidates by relevance and priority.
4. Filter irrelevant, stale, unsafe, duplicate, or unauthorized material.
5. Compress material only when fidelity can be preserved or loss is acceptable.
6. Inject selected material into the target cognitive step.
7. Expire task-scoped Context when it is no longer valid.
8. Produce a bounded Context package when Context is recorded as an Artifact.
9. Preserve provenance and inclusion rationale.

## Context Budget

Budget is a behavioral constraint, not a storage or API format.

The Context Builder SHOULD reserve budget for:

- Goal and Constraints
- required system or project rules
- selected Skill guidance
- high-priority evidence
- Planner needs
- Review needs
- expected output

The Context Builder MUST NOT treat larger context as automatically better.

## Skill Participation

Skills may participate as Context material when selected.

Skill guidance SHOULD be included only when:

- trigger conditions match
- the Skill is relevant to the Goal
- the Skill is compatible with the host environment
- the budget impact is justified

Skill guidance MUST remain distinguishable from user instructions, Memory, and Provider evidence.

## Memory Participation

Memory may participate only after retrieval and selection.

The Context Builder SHOULD check:

- scope match
- provenance
- freshness
- confidence
- conflict with current evidence
- retention sensitivity

Memory MUST NOT inject itself invisibly.

## Provider Participation

Providers supply candidate material.

Providers do not own final inclusion decisions unless the implementation explicitly declares a combined Provider and Context role.

## Output

The Context Builder produces Context.

The output SHOULD include:

- included material
- source references
- priority or ordering
- budget assumptions
- compression notes when applicable
- excluded material summary when relevant
- unresolved context gaps

## Reviewability

Review MUST be able to evaluate whether Context was sufficient, excessive, stale, biased, or missing required source material.
