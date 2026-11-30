# AI Workforce OS · 硅基员工操作系统

[中文](#中文) · [English](#english)

## 中文

**项目状态**　私有研究项目 · v0.1 设计与验证

AI Workforce OS 帮助团队把目标交给可持续承担岗位职责的 AI 智能体，并追踪分工、执行、预算、审批和成果。负责人授权任务并作最终验收。

### 第一版要解决的问题

负责人分派一项边界清楚的软件任务。AI 交付一份可审阅的 Git 补丁，并附上可独立复跑的测试结果。负责人根据补丁和证据决定接受或退回。试验使用隔离工作区和合成数据。

### 架构与进展

| 组件 | 职责与状态 |
|---|---|
| **Paperclip** | 管理组织、目标、任务分派、运行记录、预算和审批。已用于本地团队试验。 |
| **本地执行与独立验收** | 通过 Paperclip 适配器运行本地模型，产出补丁，并在独立环境里验证。Codex 是工具型智能体的候选执行路径。 |
| **Archon** | 可重复工作流的候选。试验发现重复派发会产生新运行，当前基线采用独立验证器，接入暂缓。 |
| **OpenHands** | 隔离执行环境的候选。试验通过了鉴权和容器隔离检查，工作目录边界未通过验收，接入暂缓。 |

待验证的接入按实际工作流和执行需求推进。 [验证结果](docs/research.md#v01-evaluation-and-decisions) · [接入决策](docs/adr/0001-modular-integration.md)

### 文档

- [产品愿景](docs/vision.md)
- [架构与接入约定](docs/architecture.md)
- [MVP 路线图与验收标准](docs/roadmap.md)
- [上游版本、部署与试验结果](docs/research.md)
- [本地模型复跑与 Paperclip 审核试验](experiments/local-model-replay/README.md)
- [架构决策](docs/adr/0001-modular-integration.md)
- [协作规范](AGENTS.md)

### 初始任务

| Issue | 交付目标 | 依赖 |
|---|---|---|
| [#1 Paperclip 调研](https://github.com/AppleEggX/AI-Workforce-OS/issues/1) | 可复现的本地部署和已验证的限制 | 起点 |
| [#2 首支 AI 员工团队](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) | 两轮有记录的试验及可审阅交付物 | #1 |
| [#3 Paperclip → Archon](https://github.com/AppleEggX/AI-Workforce-OS/issues/3) | 判断已观测的流程缺口是否值得接入 | #2 |
| [#4 Paperclip → OpenHands](https://github.com/AppleEggX/AI-Workforce-OS/issues/4) | 判断隔离与执行生命周期是否值得接入 | #2 |

采用最小权限，明确预算上限，保留可审计证据。优先使用上游能力并保持组件可替换。仓库只保留必要的项目记录，凭据和真实企业数据保存在工作区之外。

### 许可

本私有仓库的开源许可待定。引入或分发第三方代码前，需核对上游许可与分发义务。

## English

**Status**　Private research project · v0.1 design and validation

AI Workforce OS helps teams assign goals and ongoing responsibilities to AI agents and track delegation, execution, budgets, approvals, and results. The owner authorizes work and makes the final acceptance decision.

### First milestone

The owner assigns a bounded software task. The AI delivers a reviewable Git patch and test results that someone else can reproduce. The owner uses that evidence to accept the patch or request changes. Trials use isolated workspaces and synthetic data.

### Architecture and progress

| Component | Responsibility and status |
|---|---|
| **Paperclip** | Manages organizations, goals, assignments, run records, budgets, and approvals. Used in the local team trial. |
| **Local execution and independent verification** | Runs a local model through a Paperclip adapter, generates a patch, and verifies it in an independent environment. Codex is a candidate for tool-enabled execution. |
| **Archon** | Candidate for repeatable workflows. The trial observed duplicate dispatch creating a new run. The current baseline uses the independent verifier and defers integration. |
| **OpenHands** | Candidate for isolated execution. The trial passed authentication and container isolation checks and failed task-workspace containment. Integration is deferred. |

Integration decisions follow observed workflow and execution needs. [Validation results](docs/research.md#v01-evaluation-and-decisions) · [Adoption decisions](docs/adr/0001-modular-integration.md)

### Documentation

- [Product vision](docs/vision.md)
- [Architecture and integration contracts](docs/architecture.md)
- [MVP roadmap and acceptance criteria](docs/roadmap.md)
- [Pinned upstream versions, deployment, and trial findings](docs/research.md)
- [Local model replay and Paperclip review pilot](experiments/local-model-replay/README.md)
- [Architecture decisions](docs/adr/0001-modular-integration.md)
- [Collaboration instructions](AGENTS.md)

### Initial issues

| Issue | Deliverable | Dependency |
|---|---|---|
| [#1 Paperclip research](https://github.com/AppleEggX/AI-Workforce-OS/issues/1) | Reproducible local setup and verified limits | First |
| [#2 First AI employee team](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) | Two measured trials and reviewable deliverables | #1 |
| [#3 Paperclip → Archon](https://github.com/AppleEggX/AI-Workforce-OS/issues/3) | Decide whether an observed workflow gap warrants integration | #2 |
| [#4 Paperclip → OpenHands](https://github.com/AppleEggX/AI-Workforce-OS/issues/4) | Decide whether isolation and runtime lifecycle warrant integration | #2 |

Use least privilege, explicit budgets, and auditable evidence. Prefer upstream capabilities and keep components replaceable. Keep the project record in Git and keep credentials and real enterprise data outside the workspace.

### License

The license for this private repository is pending. Review upstream license terms and redistribution obligations before incorporating or distributing third-party code.
