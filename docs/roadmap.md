# v0.1 roadmap and experiment protocol

Evaluate the gates from recorded executions and artifacts. Use the linked issues for results and adoption decisions. The v0.1 experiments use synthetic data and extend the baseline only when a gate supports it.

| Gate | Required output | Dependency |
|---|---|---|
| [#1 Paperclip architecture and deployment](https://github.com/AppleEggX/AI-Workforce-OS/issues/1) | Pinned setup, local smoke evidence and documented limits | First |
| [#2 First AI employee team](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) | Repeatable team delivery, direct-agent baseline and owner decision | #1 |
| [#3 Archon spike](https://github.com/AppleEggX/AI-Workforce-OS/issues/3) | Reproducible SOP comparison and adopt or defer decision | #2 |
| [#4 OpenHands spike](https://github.com/AppleEggX/AI-Workforce-OS/issues/4) | Reproducible runtime comparison and adopt or defer decision | #2 |

## Phase 0 — Paperclip setup (Issue #1)

Record the release and source revision, operating system and runtime versions, configuration and install/start/stop commands in [research.md](research.md). Start a fresh local instance, probe health, confirm loopback binding and stop it cleanly. Record the supported API, native agent adapter, wake behavior, permission boundaries and observed versus enforceable budget controls. Review the upstream license and list open questions before Phase 1. The acceptance deliverable is a reproducible installation plan and known gaps, including any smoke-test limitation.

## Phase 1 — First AI employee team (Issue #2)

### Fixture and roles

Use a new Git repository with no remote, no secrets and a pinned base commit. The task is to build a Python 3 CLI that reads a JSON array of nonnegative integer cent amounts and emits `count` and `total_cents`. An empty array emits two zeros. Negative values, booleans, non-integers, invalid JSON and non-arrays produce a diagnostic on stderr and a nonzero exit without a partial result. Use the standard library. The task has one product acceptance owner, one AI manager, one developer and one independent reviewer. Record if one approved runtime serves multiple roles with separate session state.

The owner approves the goal. The baseline selects a compatible local model when available, or a billable provider only with an owner-approved credential and effective ceiling. Set time, token and run allowances in both paths. The manager creates the implementation and review tasks. The developer submits a Git patch, base revision and test output from `python -m unittest discover -s tests`. The reviewer checks the pinned patch against the specification and reports pass or requests changes. The owner independently reapplies the patch to a fresh checkout, reruns tests and records accept or reject. Record the patch digest at review and owner acceptance. The fixture has no merge or publish capability.

### Comparison and safety checks

Use one direct-agent control run and two team runs from identical clean copies of the base, with the same model/version, task specification, test suite, limits and comparable allowed tools. Reset agent context and workspaces before each run. Use identical owner criteria. Report failures, retries and manual assistance for all attempts. Use a separate deliberately long-running test to request cancellation and verify no active worker or additional writes after confirmed stop. Check that an unapproved or over-limit attempt cannot enter the billable run path and that an agent cannot accept or publish its own work. Run Phase 1 with an owner-approved model only after validating the applicable controls.

### Evidence and pass criteria

- Both team trials produce a reviewed, independently reproducible patch. Each has visible goal, task assignment and test results. In the synthetic experiment, exercise an agent denial and a recorded decision by the fixture operator, with any override justified by the evidence. Real deliverable acceptance remains with the human owner. Record the direct run under the same criteria.
- Retain a redacted run record per attempt with goal, task, agent and run IDs, base revision, patch and test hashes, status, timestamps, retries, approvals, stop/cleanup, interventions, usage source, amount or `unknown`, and one evidence pointer per claim.
- Report accepted/attempted outputs, wall time from admission to owner decision, interventions per attempt, cost per accepted output and audit completeness. If measured cost is unknown, report the gap, keep the admission ceiling independently enforced and leave the comparison's cost field unknown.
- Publish failures and limitations with the result. Record a short decision on whether Phase 1 exposed a concrete SOP gap or runtime gap for either spike.

## Phase 2 — Archon SOP comparison (Issue #3)

Use an observed Phase 1 gap such as a skipped validation command or inconsistent review evidence. Reproduce it from the same fixture. Run a minimal local workflow that accepts the base and patch identity, applies the patch into a clean checkout, runs the standard test command, collects the exit code and artifacts and waits for a human decision where needed. Use a deterministic script workflow first. Keep GitHub and other publishing plugins outside the trial. Record the pinned workflow version, CLI or API invocation, workflow/run IDs, per-step state and artifact locations.

Run one baseline and two workflow trials under the same acceptance conditions. Include a bad patch, a repeated dispatch, an interrupted execution and an explicit cancellation. Record whether the workflow catches the observed failure, keeps the patch evidence tied to the task, halts downstream steps on failure, avoids a duplicate run after a replay and confirms cancellation. Adopt only if the workflow measurably improves reproducibility or reduces manual intervention while passing these failure checks. If Phase 1 exposes no suitable SOP gap, record the baseline evidence and defer.

## Phase 3 — OpenHands runtime comparison (Issue #4)

Use the same fixture to compare the direct adapter and SDK-agent-server path. Pin the SDK and runtime artifact. Use one fresh sandbox/workspace per run, a scoped server credential, no host checkout or credential mounts, and controlled provider egress. Capture the workspace ID, conversation ID, base revision, final patch and tests. Confirm two runs have distinct writable workspaces and no cross-run access using synthetic sentinel files. Try no-token and invalid-token requests, denial of access to a synthetic path outside the checkout, a failed run and a stop during work. Verify the actual process or conversation terminates and the sandbox is removed.

Run one direct baseline and two comparable isolated trials. Record authentication, workspace creation, stop/cleanup, evidence recovery, duration, owner interventions and cost or `unknown`. Adopt only if the runtime solves a measured isolation or lifecycle gap, the denied actions remain denied, and the artifact passes the same review. A failed safety gate or a missing runtime gap leads to a defer decision. Test a combined Archon → OpenHands path only after both independent spikes pass and a specific task needs both.

## Phase 4 — Productization (conditional)

If the trials justify a shared service, review tenant isolation, identity and approval roles, a model and runtime access policy, budget enforcement, unified quality and audit evidence, and backups. Decide deployment topology, retention, SSO and a portal against actual operator gaps and an explicit availability and recovery target before allowing shared workloads.
