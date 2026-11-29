# ADR 0001 — Paperclip-first modular integration

Date: 2026-11-29
Status: Proposed

## Context
Paperclip, Archon and OpenHands address overlapping but potentially complementary concerns. Their three-way interoperability has not been tested.

## Decision proposal
Use Paperclip as the first research baseline. Keep upstream services independent; integrate through thin adapters only when needed. Do not merge source trees. Introduce Archon for proven SOP gaps and OpenHands for proven runtime gaps. Preserve a single owner for business task state.

## Alternatives
- Paperclip alone with native agents: simplest baseline, may be sufficient.
- Full integration from day one: broader capability but higher coupling and debugging burden.
- Build a new platform from scratch: maximum control, high cost and duplicated features.

## Consequences
Faster experiments and replaceable components; potential interface drift, inconsistent state and integration overhead. Record pinned versions and acceptance tests. Revisit after Phase 1.
