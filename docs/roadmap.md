# MVP roadmap

Status: Proposed; phase gates rather than calendar promises.

## Phase 0 — Research and setup
- [ ] Review Paperclip architecture, installation, adapter interface, license and security.
- [ ] Record pinned upstream versions and reproducible environment.
- [ ] Choose permitted model credentials, spend ceiling and test repository.
Gate: documented reproducible setup and reviewed permissions.

## Phase 1 — Paperclip-first POC
Create a human owner, an AI CTO/manager, a developer and reviewer (or fewer roles if sufficient). Connect a supported coding agent. Use a disposable repository to build a small tested CLI or service. No automatic production deployment.
Acceptance:
- [ ] A human-approved goal is decomposed into owned tasks.
- [ ] Agents produce a branch/PR or reviewable patch and test evidence.
- [ ] Task status, delegation and agent output are visible.
- [ ] Cost/usage is recorded or its limitations documented; spending has a defined cap.
- [ ] Human approval is required before merge; cancellation works or limitations are recorded.
- [ ] Repeat the experiment and document failures, human interventions, elapsed time and accepted-output cost.

## Phase 2 — Archon integration spike
Select a real repetitive SOP that Phase 1 cannot handle reliably. Test CLI/API invocation and status/artifact return. Compare with direct Paperclip execution.
Gate: reproducible workflow, task correlation, retry/idempotency and cancellation behavior; demonstrable value versus simpler approach.

## Phase 3 — OpenHands integration spike
Test direct task dispatch, workspace creation, artifact retrieval and cleanup. Compare agent quality, isolation, operational overhead and cost. Test Archon -> OpenHands only if required.
Gate: demonstrated end-to-end run with bounded permissions, evidence, failure recovery and justified benefit.

## Phase 4 — Productization (conditional)
Unified UX, identity/RBAC, multi-tenant isolation, model gateway, cost controls, audit, employee performance and marketplace. Prioritize based on POC findings. No production readiness claims until security and operational tests pass.

## Metrics
Accepted deliverables / attempted tasks; cost per accepted deliverable; human intervention count; time to completion; quality/test outcomes; audit completeness. Baseline against direct single-agent execution.
