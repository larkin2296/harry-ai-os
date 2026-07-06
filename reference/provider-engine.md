# Provider Engine

The Provider Engine defines reference behavior for resolving Providers and collecting candidate material.

It is not an implementation component or API.

## Purpose

Provider behavior makes source access explicit and reviewable.

Providers supply candidate information, metadata, or Capability descriptions. They do not own final Context inclusion.

## Inputs

Provider Resolution may consider:

- Goal
- Context request
- selected Skills
- Planner request
- scope
- constraints
- budget limits
- authorization boundaries
- runtime support declarations

## Reference Behavior

A conforming Provider Resolution behavior SHOULD:

1. Identify eligible Providers.
2. Check scope and authorization.
3. Determine expected output category.
4. Request candidate material or metadata.
5. Preserve provenance.
6. Report freshness and confidence when available.
7. Report refusal, absence, or uncertainty.
8. Pass candidates to Context Assembly or Capability Discovery.

## Provider Categories

Providers may supply:

- user input
- conversation state
- repository material
- documentation
- Skill metadata
- Capability metadata
- Memory records
- Review history
- runtime state
- external facts when allowed

These are source categories, not required implementations.

## Refusal and Absence

A Provider may refuse or fail to provide material.

Refusal or absence SHOULD be represented as part of the decision record when it affects Context, Planning, Review, or Completion.

## Capability Discovery

Providers may expose available Capabilities or Skills.

Capability metadata supplied by a Provider should be treated as candidate metadata until selected by the Planner or relevant selection behavior.

## Reviewability

Review should be able to inspect:

- which Providers were considered
- which Providers supplied material
- which Providers were skipped
- whether provenance was sufficient
- whether source limitations affected the outcome

