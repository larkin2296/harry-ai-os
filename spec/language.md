# Canonical Language

This document defines canonical terms for Harry AI OS. Each term has exactly one meaning in the specification.

## Adapter

An Adapter is a boundary component that translates canonical Harry AI OS entities into the interface of a specific host assistant, runtime, model environment, or tool environment.

An Adapter MUST NOT redefine core entity semantics.

## Capability

A Capability is a discoverable unit of possible behavior that can be selected, composed, constrained, and reviewed.

A Skill is one kind of Capability. Not every Capability is a Skill.

## Context

Context is the bounded set of task-relevant information made available for a specific cognitive step.

Context is not Memory. Context is not a prompt. Context is not the full conversation history.

## Execution

Execution is the act of carrying out a Plan or selected Capability within a Runtime or host assistant environment.

Execution is not a core entity. It is a reference lifecycle stage whose behavior is defined by the Reference Model.

## Memory

Memory is durable or reusable information that may influence future Context when selected through explicit retrieval and injection rules.

Memory is a possible source of Context, not Context itself.

## Planner

A Planner is the entity that transforms a Goal, Context, Constraints, and available Capabilities into an ordered Plan.

The Planner decides work structure; it does not own all Context retrieval or all Review.

## Provider

A Provider is a source that supplies candidate information, metadata, or capability descriptions to another entity through an explicit contract.

A Provider does not decide final Context inclusion unless it is also acting under a Context policy.

## Review

Review is the entity that evaluates artifacts, decisions, plans, context choices, or outcomes against requirements, principles, and acceptance criteria.

Review produces findings. It does not silently rewrite the object being reviewed.

## Runtime

A Runtime is an implementation environment that executes one or more Harry AI OS entities according to this specification.

Examples of future runtime categories may include graph runtimes, assistant-native runtimes, local runtimes, or hosted runtimes. The specification does not prefer one.

## Skill

A Skill is a documented Capability that provides task-specific procedure, constraints, expectations, or evaluation guidance.

A Skill MUST be reviewable independently from the Runtime that uses it.

## Specification

A Specification is a normative document that defines contracts and conformance requirements.

Specifications define the system. Documentation explains the system. RFCs propose changes to the system.

## Core Model

The Core Model is the normative set of first-class entities and relationships in Harry AI OS.

The Core Model defines what entities exist and how they relate; it does not define runtime implementation.

## Interface

An Interface is a language-agnostic runtime contract that defines required behavior for conforming implementations.

An Interface is not a programming API, method signature, schema, protocol, or class.

## Goal

A Goal is the user or system objective that initiates planning, context assembly, capability selection, execution, or review.

## Constraint

A Constraint is a condition that limits acceptable behavior, output, context, execution, or review.

## Artifact

An Artifact is a produced or inspected object that can be traced, reviewed, accepted, revised, rejected, recorded, or considered for Memory update.

## Contract

A Contract is the declared boundary of an entity: responsibilities, inputs, outputs, lifecycle, relationships, ownership, and extension points.
