# ADR 0001 — Paperclip-first modular integration

Date: 2026-11-29
Status: v0.1 design baseline. Provider adoption depends on the experiment gates.

## Context
Paperclip, Archon and OpenHands address overlapping but potentially complementary concerns. Their three-way interoperability has not been tested.

## Decision

Start with Paperclip and its native Codex adapter. Paperclip owns goal, issue and approval records. The assigned runtime owns its execution state. Keep separate upstream releases and add a project-owned adapter only with an integration that warrants persistent correlation, reconciliation or artifact collection. Compare Archon and OpenHands independently against the same Paperclip baseline before adopting either. Defer the combined path until a task needs both.

## Alternatives
- Paperclip alone with native agents: simplest baseline, may be sufficient.
- Full integration from day one: broader capability but higher coupling and debugging burden.
- Build a new platform from scratch: maximum control, high cost and duplicated features.

## Consequences

The baseline has one control-plane service and can use the upstream task lifecycle. Optional integrations introduce separate state and queues, so they must preserve correlation, distinguish timeout from termination, and return verifiable evidence. The project absorbs interface drift by pinning releases and running the same failure cases before upgrades. The [architecture](../architecture.md) defines the ownership and lifecycle contract.

## Revisit triggers

- Review after two Phase 1 team runs and their direct-agent comparison. Link the evidence from the issue.
- Adopt Archon only when the SOP comparison measures an improvement and passes replay, failed-input and cancellation cases.
- Adopt OpenHands only when its runtime comparison measures a gap closed and passes authentication, isolation, cleanup and artifact checks.
- If upstream removes a required capability or there is an unresolved license, control, or cost issue, defer the affected integration and keep the last verified baseline.
