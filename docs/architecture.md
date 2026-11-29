# Proposed system architecture

Status: Draft; conceptual, not implemented.

```mermaid
flowchart TD
 H[Human owner / approval authority] --> P[Paperclip: workforce control plane]
 P --> G[Adapter / integration gateway if needed]
 G -->|Standardized SOP| A[Archon: workflow engine]
 G -->|Autonomous task| O[OpenHands: execution platform]
 G -->|Direct task| C[Claude Code / Codex]
 A -. candidate adapter .-> O
 A --> C
 O --> S[Isolated workspaces and tools]
 C --> S
 S --> R[Git repository / artifacts]
 R --> G
 G --> P
```

## Boundaries
Paperclip owns business goals, employee identity, delegation and business task state. Archon owns workflow run state and step execution when used. OpenHands owns its conversation/runtime/workspace state. The proposed gateway owns correlation and transport, not business decisions. Avoid three nested autonomous schedulers and unnecessary middleware.

## Proposed adapter contract
Fields: task_id, parent_goal_id, employee_id, attempt_id, execution_kind, repository/ref, instruction, allowed_tools, budget_limit, deadline, approval_policy, idempotency_key.
Result: status, external_run_id, artifact_refs, test evidence, usage/cost (or unknown), error, timestamps, audit correlation ID.
Proposed lifecycle: queued -> running -> waiting_approval -> running -> succeeded/failed/cancelled. Terminal states immutable per attempt; retry creates a new attempt. Map upstream states explicitly.

## Reliability
Persist mappings before dispatch, deduplicate retries, authenticate callbacks, poll where callbacks are unavailable, reconcile orphaned executions and propagate cancellation. Validate timeout, restart and partial-failure behavior. Do not count costs twice across systems. Unknown usage must not be treated as zero.

## Security
Use sandboxed non-production environments and per-task scoped tokens. Store credentials outside Git. Restrict network and tool access; treat repository contents and agent output as untrusted. Enforce human approval before merge, deployment, privileged or external side effects. Record actions, approvals and evidence; redact secrets. Budget limits require actual enforcement or fail-closed dispatch; do not assume upstream tracking is enforcement.

## Deployment
Start with local Paperclip and a supported agent. Add independent services only after the first POC proves a gap. Docker Compose, Kubernetes, language, database and gateway technology remain undecided. OpenHands is an optional execution platform, not assumed to host other agents transparently.

## Open design questions
API versions, auth, async lifecycle, artifact persistence, role mapping, cost attribution, runtime isolation, licenses, update strategy, observability, operational complexity.
