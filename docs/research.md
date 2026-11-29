# Upstream research and integration hypotheses

All capability claims below are candidates for verification against pinned releases and actual tests. No three-way integration has been demonstrated.

| Project | Upstream | Research focus |
|---|---|---|
| Paperclip | https://github.com/paperclipai/paperclip | Organization, goal/task management, agent adapters, heartbeat, budget controls, approval, security |
| Archon | https://github.com/coleam00/Archon | Workflow definition, CLI/API, supported agents, script/plugin hooks, workflow lifecycle |
| OpenHands | https://github.com/OpenHands/OpenHands | Agent runtime, workspaces, isolation, API, artifact handling |
| OpenHands SDK | https://github.com/OpenHands/software-agent-sdk | Programmatic agent execution, remote server, auth and event handling |
| LoopForge | https://github.com/Tencent/LoopForge | Comparative workflow and agentic SDLC design |

## Integration hypotheses
1. Paperclip -> supported coding agent: first validate native adapter behavior.
2. Paperclip -> Archon: candidate custom process/HTTP adapter invoking documented CLI/API; verify payload, status, cancellation and artifacts.
3. Paperclip -> OpenHands: candidate adapter wrapping supported SDK/server API; verify lifecycle and credentials.
4. Archon -> OpenHands: conditional script/plugin integration; verify compatibility and whether needed at all.

## Research record template
- Project and version/commit:
- Documentation URL and date checked:
- License/SPDX and obligations:
- Deployment prerequisites:
- Supported interfaces/authentication:
- Task lifecycle and failure semantics:
- Sandbox/network/secrets boundaries:
- Cost measurement vs enforcement:
- Test procedure, evidence, result:
- Gaps and decision:

## Licensing
Private experimentation does not remove upstream license obligations. Record licenses for actual pinned versions, including dependencies and enterprise-only features. No copying or redistribution of upstream code until review. Keep the project's own licensing decision open.
