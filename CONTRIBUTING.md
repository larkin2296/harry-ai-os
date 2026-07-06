# Contributing

Thank you for considering a contribution to Harry AI OS.

This project is being designed as an open-source framework for reusable AI assistant cognition. Contributions should improve the architecture, specifications, documentation, examples, validation, or future compatibility of that framework.

## Repository Structure

```text
.
├── docs/              # Foundational design documents
│   └── rfcs/          # RFC process and design proposals
├── spec/              # Canonical Foundation Specification
├── reference/         # Canonical reference behavior model
├── interfaces/        # Language-agnostic runtime interface contracts
├── runtime/           # Minimal framework-independent Python reference runtime
├── runtimes/          # Optional runtime implementations
├── engines/           # Optional intelligent engine components
├── skills/            # Future skill specifications
├── memory/            # Future memory specifications and examples
├── graph/             # Future graph and workflow specifications
├── examples/          # Future examples and reference scenarios
├── scripts/           # Future maintenance and validation scripts
├── tests/             # Future conformance and regression tests
├── AGENTS.md          # AI assistant collaboration principles
├── ARCHITECTURE.md    # System architecture
├── CONTRIBUTING.md    # Contribution guide
├── README.md          # Project overview
└── ROADMAP.md         # Milestone plan
```

## Contribution Philosophy

Harry AI OS is documentation-first and specification-first.

Documents under `docs/` explain the system. Documents under `spec/` define the system. Documents under `reference/` define canonical behavior for conforming implementations. Documents under `interfaces/` define language-agnostic runtime contracts. Changes to entity meaning, lifecycle, relationships, interface contracts, or immutable principles should usually require an RFC.

Before adding implementation, contributors should define:

- the problem being solved
- the concept or capability being introduced
- the contract it exposes
- how it remains model-agnostic
- how it remains implementation-agnostic
- how it can eventually be tested

Major architectural changes should begin as RFCs under [docs/rfcs/](docs/rfcs/). Accepted RFCs allow implementation work to start; Draft RFCs are design discussion, not permission to implement.

## Writing Style

Write for future maintainers, not only current users.

Good documentation should be:

- clear
- precise
- structured
- vendor-neutral
- implementation-neutral unless discussing a specific adapter
- explicit about assumptions and tradeoffs

Avoid:

- hype language
- unexplained acronyms
- assistant-specific assumptions in core docs
- large prompt blocks presented as architecture
- implementation details before design exists

## Documentation Conventions

Use Markdown for documentation.

Each major design document should include:

- purpose
- scope
- key concepts
- constraints
- extension points
- validation considerations when relevant

When documenting a future feature, distinguish:

- current design
- proposed behavior
- open questions
- future implementation options

For major changes, use the RFC process rather than spreading design decisions across unrelated documents.

## Skill Conventions

Skills should be treated as reusable capability specifications, not prompt snippets.

A future skill should define:

- name
- purpose
- when to use it
- when not to use it
- required inputs
- expected outputs
- procedure
- constraints
- validation examples
- compatibility notes

Skills should be small enough to review and specific enough to test.

## Memory Conventions

Memory contributions should define scope and provenance.

When proposing memory behavior, explain:

- what should be remembered
- why it should be remembered
- who or what it applies to
- how it is updated
- how it is corrected
- how it is forgotten
- how retrieval should be evaluated

Memory should not become a hidden dumping ground for context.

## Review Conventions

Review contributions should focus on observable quality.

Useful review checks include:

- requirements coverage
- architectural alignment
- factual grounding
- consistency
- testability
- maintainability
- safety and privacy
- portability across assistants

Review should help the project improve without forcing every contribution into one rigid format.

## Pull Request Expectations

A pull request should explain:

- what changed
- why it changed
- which milestone or concept it supports
- whether an RFC is required or already exists
- whether the change is documentation-only or includes implementation
- how the change can be reviewed

For early milestones, documentation-only pull requests are expected and encouraged.
