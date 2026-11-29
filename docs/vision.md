# Product vision / 产品愿景

Scope: v0.1 design · 2026-11-29

## Problem
Current AI tools primarily execute individual requests. Organizations need digital workers with persistent responsibilities, scoped access, delegated tasks, measurable deliverables and accountable costs.

## Product thesis
AI Workforce OS is a management and execution platform for AI digital employees (硅基员工), not merely a coding assistant or chatbot. The human owner defines goals, acceptable risk, budgets and approval policies. Agents work within those boundaries.

## Target users
Initially an individual founder or platform engineering team experimenting with a small AI software organization. Enterprise multi-tenancy and broader departments are future hypotheses, not MVP commitments.

| Role | Job to be done | Observable success |
|---|---|---|
| Human owner | Assign an objective and retain control of spend, access and acceptance | Can trace a deliverable to its goal, inspect evidence and approve, reject or stop work |
| AI manager | Turn one objective into owned, bounded tasks | Each child task has a single owner, criteria and a link to the goal |
| Developer | Produce a small tested change in a disposable workspace | Patch, base commit and test output reproduce the result |
| Reviewer | Check the patch independently and report findings | Review refers to the exact artifact and clearly states pass or changes requested |

## Capability domains
- Organization: roles, hierarchy, goals, task ownership and delegation.
- Employee: identity, capabilities, context, tool access and lifecycle.
- Workflow: repeatable SOPs, quality gates and approvals.
- Execution: model/agent choice, isolated workspaces, artifact delivery.
- Governance: least privilege, audit, human override, stop controls.
- FinOps: attribution, budget enforcement, cost per accepted outcome.

## Differentiation hypothesis
Unify management, process and execution without duplicating upstream features. Measure accepted business outputs rather than number of agents or token volume.

## Success scenario
A human assigns a bounded software task; an AI manager delegates; workers produce code and test evidence; a reviewer checks quality; the human approves merge. All actions and costs can be attributed to the goal.

In the v0.1 experiment, the owner approves the goal and manually accepts a patch after review. The default experiment ends at acceptance. The owner can stop a run and see whether the worker acknowledged the stop, whether cleanup finished, and which evidence is still available.

## Operator experience

The owner starts from a Paperclip issue linked to a company goal. Its view shows the assignee, state, child tasks, recent runs, review and artifact references. The owner uses existing Paperclip views for task history, agents and budgets. The run record exposes unknown cost and cancellation awaiting confirmation explicitly. A future unified interface should follow proven gaps in this operator workflow.

## Non-goals for MVP
Autonomous production operations, unsupervised financial transactions, enterprise SSO, marketplace, custom foundation model, or rebuilding all three upstream products.

## Decisions after v0.1

Use accepted deliverables, intervention count, completion time and cost per accepted output to compare the team against direct agent execution. Expand to other roles or organizations after repeated evidence from one task class. Use the Archon and OpenHands comparisons to decide whether their benefits justify another service. The [roadmap](roadmap.md) defines how to collect that evidence.
