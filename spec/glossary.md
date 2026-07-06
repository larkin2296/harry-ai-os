# Glossary

This glossary summarizes canonical terms. Detailed definitions are maintained in [language.md](language.md).

| Term | Canonical Meaning |
| --- | --- |
| Adapter | Boundary component that translates canonical entities to a specific host or runtime interface |
| Artifact | Produced or inspected object that can be traced, reviewed, accepted, revised, rejected, recorded, or considered for Memory update |
| Capability | Discoverable unit of possible behavior |
| Constraint | Condition limiting acceptable behavior or output |
| Core Model | Normative set of first-class entities and relationships |
| Context | Bounded task-relevant information for a specific cognitive step |
| Contract | Declared boundary of an entity |
| Execution | Carrying out a plan or capability in a runtime or host environment |
| Goal | Objective that initiates work |
| Interface | Language-agnostic runtime contract for conforming implementations |
| Memory | Durable or reusable information that may influence future context |
| Planner | Entity that transforms goal, context, constraints, and capabilities into a plan |
| Provider | Source that supplies candidate information, metadata, or capability descriptions |
| Review | Evaluation of artifacts, decisions, plans, context choices, or outcomes |
| Runtime | Implementation environment for Harry AI OS entities |
| Skill | Documented capability with task-specific procedure or guidance |
| Specification | Normative document that defines system contracts |

## Ambiguous Terms to Avoid

The following terms SHOULD NOT be used as canonical entities unless future RFCs define them:

- agent
- prompt
- workflow
- chain
- tool
- brain
- plugin
- module

These words may appear in explanatory documentation, but they MUST NOT replace the canonical entity names without an accepted specification change.
