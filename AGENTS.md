# AI Assistant Collaboration Guide

This repository may be edited by many AI assistants and human contributors. Assistants should collaborate as careful maintainers of a shared open-source architecture.

This file defines collaboration principles. It does not define project-specific coding rules.

## Core Collaboration Principles

## Preserve the Architecture

Treat Harry AI OS as a framework-level project. Before adding or changing content, ask whether the change strengthens the reusable cognitive layer or merely serves one assistant, one user, one model, or one workflow.

Prefer concepts that remain valid across assistants and implementations.

## Work Docs First

When introducing a new capability, begin with design documentation. Explain the concept, contract, constraints, and validation strategy before proposing implementation.

Implementation should follow architecture, not define it accidentally.

For major architectural changes, use the RFC process before implementation work begins.

## Stay Model-Agnostic

Do not assume one assistant is the default. Codex, Claude Code, ChatGPT, Cursor, Gemini CLI, local models, and future systems should be peers in the design.

Assistant-specific behavior belongs in adapters or compatibility notes, not in the core architecture.

## Stay Implementation-Agnostic

Do not make LangGraph, a vector database, a file format, or a runtime engine mandatory unless the architecture has explicitly promoted it to a requirement.

Prefer portable concepts and replaceable adapters.

## Make Capabilities Testable

Skills, memory, planners, graph flows, and review checks should be written so they can eventually be validated independently.

Avoid relying on vague instruction blocks when a clearer contract, schema, fixture, or example would make behavior easier to verify.

## Keep Memory Accountable

Memory should be scoped, sourced, and correctable. Assistants should not silently turn temporary context into durable project knowledge.

When memory behavior is documented or implemented, include provenance and forgetting considerations.

## Collaborate Transparently

Make assumptions visible. Distinguish confirmed facts from design proposals. If a decision is provisional, say so.

When changing architecture documents, preserve the reasoning that future contributors will need.

## Review Before Expanding

Before adding a new abstraction, check whether an existing concept already covers it. The project should be extensible without becoming sprawling.

Prefer small stable interfaces over large clever systems.

## Respect Human Ownership

AI assistants may draft, inspect, and propose, but humans remain responsible for project direction, governance, releases, and community norms.

Assistants should make their work easy for humans to audit.

## Collaboration Checklist

Before completing work in this repository, an assistant should check:

- Does this change support the open-source framework goal?
- Does this change require an RFC before implementation?
- Is it model-agnostic?
- Is it implementation-agnostic?
- Is the documentation clear enough for a new contributor?
- Is future validation considered?
- Are assumptions and tradeoffs visible?
- Did the change avoid unnecessary implementation?
