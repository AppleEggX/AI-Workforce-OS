# AI Workforce OS

> Build, Orchestrate and Govern Your AI Workforce.
>
> 构建、编排与治理你的 AI 数字劳动力。

**Status:** Concept / Discovery · Private research project · v0.1 draft

## Vision

AI Workforce OS aims to provide a unified control plane for goal-driven digital employees: roles, responsibilities, delegation, workflows, execution, budgets, human approvals and auditable outcomes.

我们希望探索如何将 AI Agent 从一次性工具升级为可持续承担岗位职责、可管理、可治理的硅基员工。人类保留最终决策权与高风险操作的批准权。

## Proposed architecture

| Component | Candidate | Responsibility |
|---|---|---|
| Workforce control plane | [Paperclip](https://github.com/paperclipai/paperclip) | Organization, goals, employees, delegation, budgets |
| Workflow orchestration | [Archon](https://github.com/coleam00/Archon) | Repeatable SOPs, workflow execution, quality gates |
| Agent execution | [OpenHands](https://github.com/OpenHands/OpenHands), Claude Code, Codex | Task execution, tools and workspaces |
| Integration gateway | Project-owned adapters, if needed | Routing, task correlation, state and cost reconciliation |
| Infrastructure | To be decided | Isolation, secrets, model access, logs |

These are candidate components, not a verified integration. The project starts with Paperclip; Archon and OpenHands are optional extensions subject to evidence and license review.

## Initial objective

Run a small AI software team that can take one human-approved goal, delegate bounded tasks, deliver a reviewable artifact, and report status, evidence and cost. No production deployment or privileged operations in the initial experiment.

## Documentation

- [Product vision](docs/vision.md)
- [Proposed architecture](docs/architecture.md)
- [MVP roadmap and acceptance criteria](docs/roadmap.md)
- [Upstream research and integration hypotheses](docs/research.md)
- [Architecture decisions](docs/adr/0001-modular-integration.md)
- [Agent collaboration instructions](AGENTS.md)

## Working principles

- Human authority, least privilege, explicit budgets and auditable actions.
- Prefer upstream capabilities before building custom services.
- Keep upstream projects independently replaceable.
- Treat integration claims as hypotheses until tested.
- Never commit secrets, real enterprise data or credentials.
- GitHub documents and issues are the project record.

## License

Not selected. This private research repository does not grant a public license. Review upstream licenses and redistribution obligations before incorporating or distributing third-party code.
