# IContextProvider

## Purpose

IContextProvider defines the contract for supplying candidate Context material.

IContextProvider is a Provider role, not a separate Core Model entity.

## Required Behavior

An IContextProvider implementation MUST:

- declare the material it can provide
- declare scope
- declare freshness expectations
- provide provenance
- report trust or confidence when available
- report refusal or absence
- preserve source boundaries

## Inputs

IContextProvider may receive:

- Goal
- Context request
- scope
- Constraints
- selected Skills
- budget limits
- authorization policy

## Outputs

IContextProvider may produce:

- Context candidates
- provenance metadata
- freshness metadata
- confidence metadata
- refusal response
- absence response
- limitation warning

## Lifecycle Obligations

IContextProvider MUST support these lifecycle meanings:

- Declared
- Discovered
- Requested
- Responded
- Selected or rejected by Context assembly
- Reviewed
- Updated or retired

## Non-Responsibilities

IContextProvider MUST NOT:

- decide final Context inclusion
- bypass Context filtering
- mutate Memory unless it also declares IMemory support
- select the Plan
- hide provenance

## Conformance

A runtime claiming IContextProvider support MUST be able to explain which Providers were considered, queried, used, skipped, or rejected.

