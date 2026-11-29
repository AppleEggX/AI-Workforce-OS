# v0.1 architecture and integration contracts

The system coordinates a bounded software task from a human-approved objective to a reviewed artifact. Paperclip provides the control plane. The local comparison used its `process` adapter and a constrained local model. Classic Codex remains the native path for a tool-enabled trial. Archon and OpenHands have separate adoption gates in the [roadmap](roadmap.md).

```mermaid
flowchart LR
    H[Human owner] --> P[Paperclip goals, tasks, decisions]
    P --> N[Agent adapter]
    N --> W[Disposable checkout]
    W --> E[Patch, tests, run evidence]
    E --> P
    P -. optional dispatch .-> G[Integration adapter and run records]
    G -. SOP experiment .-> A[Archon]
    G -. runtime experiment .-> O[OpenHands SDK and agent server]
    A --> E
    O --> E
```

## Ownership and access

| Record or action | Owner | Rule |
|---|---|---|
| Goal, issue and assignment | Paperclip | One business task ID, one current assignee, explicit parent goal and acceptance criteria |
| Approval and final task disposition | Human owner in Paperclip | Record the actor, decision, reason and exact artifact or run covered. A changed artifact requires a fresh decision. |
| Native execution and its logs | Paperclip adapter | Use the native run ID. Preserve failed attempts and correlate them to the issue. |
| External workflow or runtime execution | Archon or OpenHands | Upstream owns its run/session status and workspace. The adapter persists the mapping and reconciles observations. |
| Evidence | Trial artifact directory | Keep a run manifest, patch and test output. Record SHA-256 for reviewable artifacts and link them from the issue. |
| Spend and usage | Provider for billing, Paperclip for company reporting | Record the source, currency, usage and reconciliation status. Keep logical run totals distinct from provider bills. |

The human configures tools, credentials and budgets. The manager can delegate within the approved goal. The developer can write in the assigned checkout. The reviewer is read-only for the submitted artifact and can request changes. Agents may propose a patch and report findings. Git write credentials, production credentials, and authority to merge, deploy or change permissions stay outside the trial environment.

## Task and execution lifecycle

The business sequence is `approved goal → assigned task → execution → independent test → review → owner decision`. Execution success means the specified artifacts and test results are available. The human accepts or rejects their business outcome. A rejected patch can lead to a new attempt. Preserve the original artifact, test result and review. A model review verdict cannot satisfy the deterministic test gate. If the test and the reviewer disagree, record both and require an explicit operator disposition for the artifact digest.

For an optional external adapter, use these project-owned states. Map the pinned upstream states for each provider at integration time.

| Attempt state | Entry and exit |
|---|---|
| `queued` | Persist a dispatch record before calling upstream. Admit one live attempt per task and step. |
| `running` | Upstream accepted the request or reconciliation resolved its ID. Record the upstream identity before acknowledging the dispatch locally. |
| `waiting_approval` | Upstream or the project gate needs a human decision. Approve only the recorded action and artifact. Rejection ends the attempt or takes the upstream's documented reject path. |
| `cancel_requested` | Persist intent before signaling upstream and stop new work for the task. Reconcile until termination and report cleanup separately. |
| `succeeded`, `failed`, `cancelled` | Terminal and immutable per attempt. Use success after evidence is collected, failure for explicit failure or deadline reached with a confirmed stop, and cancelled for confirmed cancellation. |

If dispatch or stop times out with an unknown result, keep the record in its current nonterminal state with `reconciliation_required`. Retain logs and query upstream or escalate to the owner. Terminal evidence outranks stale progress events. If completion wins a race with cancellation, retain the result and mark it late for owner review while keeping the task closed to further execution. An execution lease prevents parallel dispatch. Expiration transfers reconciliation responsibility and never proves the upstream stopped.

## Optional adapter boundary

The native baseline uses Paperclip's own API and run records. The following logical contract applies when a spike needs a project-owned adapter. Use a single local worker and transactional storage for the first implementation that needs durable reconciliation. Choose transport after verifying the pinned API and its failure semantics.

| Operation | Contract |
|---|---|
| Dispatch | Inputs are `contract_version`, `correlation_id`, `goal_id`, `task_id`, `employee_id`, `step_id`, `attempt_id`, provider and version, instruction, checkout/ref, tool policy, deadline, budget policy and approval policy. Secrets are resolved by reference at runtime. |
| Observe | Returns upstream run ID, normalized state, observed time, source state, pending approval, allowed next actions, and stable error or reconciliation information. Use polling first if the upstream supports lookup. |
| Cancel | Inputs are attempt ID, reason and actor. Returns the recorded request and later observed termination. Repeat calls return the existing request. |
| Collect | Returns artifact type, path or link, digest and size, base revision, test command and exit code, timestamps, usage source and status, and a log pointer. Validate paths and size before reading from any workspace. |

Use one durable idempotency key per attempt, scoped to the task and step. Store a canonical request digest beside it. A replay with the same key and input returns the prior record. The same key with changed input is a conflict. On timeout after sending, look up by upstream ID or correlation before retry. An upstream that cannot recover an ambiguous dispatch needs manual reconciliation, or fails the adoption gate if that is unacceptable for the workflow. Operator-approved retry creates a fresh attempt linked to its predecessor. Bound dispatch time and polling backoff by the task deadline. Persist the dispatch intent and projection separately from any volatile subprocess output.

Authenticate any future callbacks and validate replay windows and upstream IDs before applying them. An event is a hint to reconcile with the authoritative run. Never let an adapter set business acceptance from external execution success. Record duplicate delivery, cancellation and ambiguous lookup in the trial evidence.

## Local topology and operational controls

- Use one disposable Linux environment, loopback Paperclip and its local database, one host or sandbox slot per active worker, and a synthetic Git repository with no remote for the baseline. Use a fresh workspace and agent state per comparison trial.
- Set an owner-approved total and per-run allowance before billable use and make the provider ceiling effective for the selected credential if available. Set time, run, and tool limits independently. Turn off interval scheduling for the first task and demonstrate how automatic wakes and direct starts behave. Unknown or unbounded spend blocks further billable admission until the owner resolves it.
- Keep keys outside the fixture checkout and retain only redacted logs and evidence. Use bounded egress for the selected provider. Treat repository content, tool output and upstream artifacts as data. The worker's environment enforces capabilities even when instructions request more access.
- Keep review evidence available through the trial, then remove disposable agent workspaces and access with the owner-approved retention window. Cancellation confirmation includes a final status, remaining processes or sessions, and cleanup verification. A stopped control plane alone cannot prove an external run stopped.
- Observe issue/attempt IDs, dispatch latency, run duration, final state, approval history, cancellation and cleanup outcomes, and attributable usage. Check runtime health, database startup and worker availability separately before admission.

## Expansion boundary

Introduce Archon only for a demonstrated SOP gap. Introduce OpenHands only for a demonstrated runtime gap. Evaluate an Archon-to-OpenHands path after both independently pass and only for a task requiring both. A future shared service needs tenant isolation, identity, managed secrets, audit retention, backup and recovery, and a model gateway. Set those contracts once the local trials identify actual operational requirements and authorization boundaries.
