# Skills

Skills are reusable capability specifications.

They describe specialized work an assistant can perform when a task matches a defined scope. A skill should improve consistency without binding the project to one model, assistant, or runtime.

Skills may eventually act as context providers by supplying task-relevant procedure, constraints, and examples. That does not mean skills should become prompt blobs. Skill injection should remain explicit and reviewable.

## What a Skill Is

A skill is a documented capability that includes:

- purpose
- trigger conditions
- required inputs
- expected outputs
- procedure
- constraints
- validation examples
- compatibility notes

## What a Skill Is Not

A skill is not merely a prompt snippet.

A skill should not hide essential behavior inside a long instruction block that cannot be validated, versioned, or reused.

## Skill Lifecycle

A mature skill may move through these stages:

- proposal
- design
- examples
- validation fixtures
- implementation support
- compatibility testing
- maintenance

## Skill Boundaries

Skills should be specific enough to be useful and small enough to review.

If a skill tries to manage unrelated tasks, it should probably be split. If two skills require the same assumptions, those assumptions may belong in the core specification or a shared principle.

## Skill Validation

Future validation should answer:

- Did the skill trigger at the right time?
- Did it decline tasks outside its scope?
- Did it request or use the right context?
- Was skill guidance injected through an explicit context path?
- Did it produce the expected artifact?
- Did it respect constraints?
- Did it work across more than one assistant?
