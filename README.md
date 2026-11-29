# AI Workforce OS

> Build, Orchestrate and Govern Your AI Workforce.
>
> 构建、编排与治理你的 AI 数字劳动力。

**Status:** Private research project · v0.1 design and validation plan

## Vision

AI Workforce OS aims to provide a unified control plane for goal-driven digital employees: roles, responsibilities, delegation, workflows, execution, budgets, human approvals and auditable outcomes.

我们希望探索如何将 AI Agent 从一次性工具升级为可持续承担岗位职责、可管理、可治理的硅基员工。人类保留最终决策权与高风险操作的批准权。

## v0.1 architecture

| Component | Candidate | Responsibility |
|---|---|---|
| Workforce control plane | Paperclip | Organization, goals, employees, delegation, approvals and reported budgets |
| Baseline agent execution | Paperclip's Codex adapter | Scoped tasks, disposable checkout, reviewable patch and test results |
| Workflow integration candidate | Archon | A repeatable SOP with explicit steps, outputs and a gate |
| Runtime integration candidate | OpenHands SDK and agent server | Isolated execution, workspace lifecycle and artifacts |
| Integration boundary | Project-owned adapter, introduced with the first justified integration | Dispatch, run correlation, reconciliation, cancellation and evidence |

Paperclip and independent deterministic tests are the v0.1 baseline. The local trials exercised task delivery, cancellation and approval. Archon and OpenHands remain integration candidates after the recorded experiments. [Evaluation and decisions](docs/research.md#v01-evaluation-and-decisions)

## Initial objective

Run a small AI software team that takes one human-approved goal, delegates bounded tasks, delivers a reviewable artifact and reports status, evidence and cost. The owner controls authorization and final acceptance. The [experiment protocol](docs/roadmap.md#phase-1--first-ai-employee-team-issue-2) specifies the task, baseline, evidence and pass criteria.

## Documentation

- [Product vision](docs/vision.md)
- [Architecture and integration contracts](docs/architecture.md)
- [MVP roadmap and acceptance criteria](docs/roadmap.md)
- [Pinned upstream findings and deployment validation](docs/research.md)
- [Architecture decisions](docs/adr/0001-modular-integration.md)
- [Agent collaboration instructions](AGENTS.md)

## Working principles

- Human authority, least privilege, explicit budgets and auditable actions.
- Prefer upstream capabilities before building custom services.
- Keep upstream projects independently replaceable.
- Treat integration claims as hypotheses until tested.
- Never commit secrets, real enterprise data or credentials.
- GitHub documents and issues are the project record.

## Initial issues

| Issue | Outcome | Dependency |
|---|---|---|
| [#1 Paperclip research](https://github.com/AppleEggX/AI-Workforce-OS/issues/1) | Reproducible baseline setup and verified upstream limits | First |
| [#2 First AI employee team](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) | Two measured runs that produce a reviewable deliverable | #1 |
| [#3 Paperclip → Archon](https://github.com/AppleEggX/AI-Workforce-OS/issues/3) | Decision on whether a measured SOP gap warrants an integration | #2 |
| [#4 Paperclip → OpenHands](https://github.com/AppleEggX/AI-Workforce-OS/issues/4) | Decision on whether runtime isolation and lifecycle warrant an integration | #2 |

The roadmap defines the experiment gates and the issues hold the execution evidence and adoption decisions.

## License

Not selected. This private research repository does not grant a public license. Review upstream licenses and redistribution obligations before incorporating or distributing third-party code.
