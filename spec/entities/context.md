# Context

## Purpose

Context is the bounded set of task-relevant information made available for a specific cognitive step.

Context exists to make information selection explicit, budgeted, traceable, and reviewable.

## Responsibilities

Context MUST define:

- included information
- source provenance
- scope
- relevance rationale
- priority or ordering when applicable
- budget assumptions
- filtering or compression decisions when applicable
- intended cognitive step

## Non-Responsibilities

Context MUST NOT:

- be treated as the full conversation history
- be treated as Memory
- decide the Plan
- execute Capabilities
- permanently store information
- hide source provenance

## Lifecycle

Context follows this formal lifecycle:

1. Collect
2. Normalize
3. Rank
4. Filter
5. Compress
6. Inject
7. Use
8. Review
9. Expire
10. Record when justified

Context is usually task-scoped unless explicitly recorded as an Artifact or Memory candidate.

## Collect

Collect gathers candidate material from eligible Providers, Memory, selected Skills, user input, conversation state, runtime state, or prior Review findings.

Collect MUST preserve source boundaries and provenance.

## Normalize

Normalize prepares candidate material for comparison without changing its meaning.

Normalize MAY align terminology, scope labels, provenance metadata, confidence signals, or budget estimates.

Normalize MUST NOT hide source differences or erase uncertainty.

## Rank

Rank orders candidate material by relevance and priority for the intended cognitive step.

Rank SHOULD consider Goal fit, Constraints, freshness, source reliability, user authority, risk of omission, and budget impact.

## Filter

Filter excludes candidate material that should not be included.

Filtering MAY be based on irrelevance, staleness, duplication, policy, privacy, contradiction, low confidence, or budget pressure.

Filtering decisions SHOULD be reviewable when they affect outcome quality.

## Compress

Compress reduces selected material when budget requires it or when a smaller representation is sufficient.

Compression MUST preserve provenance and SHOULD identify whether the transformation is lossy.

Compression MUST NOT silently convert uncertainty into certainty.

## Inject

Inject makes selected Context available to the target cognitive step.

Injected Context MUST remain distinguishable by source category, especially user input, Skill guidance, Memory, Provider evidence, and Review findings.

## Expire

Expire removes or invalidates task-scoped Context when it is no longer appropriate for use.

Expired Context MUST NOT influence future behavior unless it is explicitly recorded as an Artifact, Memory candidate, or other accepted durable record.

## Inputs

Context MAY be assembled from:

- Goal
- Constraints
- user input
- conversation state
- Provider output
- selected Memory
- selected Skill guidance
- tool output
- prior Review findings
- runtime state

## Outputs

Context produces:

- bounded context package
- source and provenance metadata
- inclusion and exclusion rationale
- budget metadata
- compression metadata when applicable

## Relationships

- Provider supplies candidate Context material.
- Memory may be selected into Context.
- Skill guidance may be selected into Context.
- Planner consumes Context.
- Review evaluates Context selection and fidelity.
- Adapter renders Context for a host environment.

## Ownership

The Context owner is the entity or runtime component responsible for assembling and recording the Context package.

Providers own source material. Context owns inclusion decisions.

## Examples

- A task-scoped package containing user goal, relevant repository files, one accepted Skill, and two Memory records.
- A review-scoped package containing an artifact, requirements, and prior findings.

## Future Extension Points

- context package metadata model
- token budget policy
- context priority rules
- compression policy
- conflict representation
- context audit trail
- context compatibility levels
