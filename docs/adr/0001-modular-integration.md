# ADR 0001 — Paperclip-first modular integration

Date: 2026-11-29
Status: v0.1 design baseline. Provider adoption depends on the experiment gates.

## Context
Paperclip, Archon and OpenHands address overlapping but potentially complementary concerns. Their three-way interoperability has not been tested.

## Decision

Start with Paperclip. Paperclip owns goal, issue and approval records, and the assigned runtime owns execution state. Use the native Codex path for a tool-enabled trial. The first local experiment used the process adapter for a bounded Ollama model. Require a digest-linked deterministic test before owner acceptance. Keep separate upstream releases and introduce an integration adapter when a measured need warrants persistent correlation, reconciliation or artifact collection.

## Alternatives
- Paperclip alone with native agents: simplest baseline, may be sufficient.
- Full integration from day one: broader capability but higher coupling and debugging burden.
- Build a new platform from scratch: maximum control, high cost and duplicated features.

## Consequences

The baseline has one control-plane service and can use the upstream task lifecycle. Optional integrations introduce separate state and queues, so they must preserve correlation, distinguish timeout from termination, and return verifiable evidence. The project absorbs interface drift by pinning releases and running the same failure cases before upgrades. The [architecture](../architecture.md) defines the ownership and lifecycle contract.

## v0.1 adoption decisions

- Defer Archon integration for the current fixture. Archon produced review evidence, rejected the failing patch and stopped downstream work. Paperclip plus the independent verifier already catches the same defect. The observed duplicate launch also requires a durable admission record. Revisit when a repeated multi-step workflow needs orchestration and the adapter can reconcile replays. [Issue #3](https://github.com/AppleEggX/AI-Workforce-OS/issues/3)
- Defer OpenHands integration. The tested agent server authenticated requests and isolated two containers, while an authenticated request could read a synthetic file inside the same container and outside its task checkout. The checkout boundary gate failed. Revisit with verified filesystem restrictions and artifact filtering before enabling model-backed comparison. [Issue #4](https://github.com/AppleEggX/AI-Workforce-OS/issues/4)
- Keep independent validation before the owner decision. The model reviewer can miss a failing case or reject a passing patch. Record the evidence and rationale for any override in the approval. [Issue #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2)

## Revisit triggers

- Review after two Phase 1 team runs and their direct-agent comparison. Link the evidence from the issue.
- Adopt Archon only when the SOP comparison measures an improvement and passes replay, failed-input and cancellation cases.
- Adopt OpenHands only when its runtime comparison measures a gap closed and passes authentication, isolation, cleanup and artifact checks.
- If upstream removes a required capability or there is an unresolved license, control, or cost issue, defer the affected integration and keep the last verified baseline.
