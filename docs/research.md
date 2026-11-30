# Pinned upstream research and deployment validation

Source and release metadata checked on 2026-11-29. Each experiment records its resolved version, environment and result in the corresponding issue.

| Component | Selected release and source revision | License and role |
|---|---|---|
| Paperclip | [v2026.1117.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1117.0), `c0f132898d2a2677312d8c72096187b27a3d9a38`; npm `paperclipai@2026.1117.0` | [MIT root license](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/LICENSE). v0.1 control plane. |
| Archon | [v0.17.1](https://github.com/coleam00/Archon/releases/tag/v0.17.1), `4bc397da7dd503be5de8822a6d868f394cacc205` | [MIT root license](https://github.com/coleam00/Archon/blob/v0.17.1/LICENSE). SOP comparison candidate. |
| OpenHands SDK and agent server | [v1.64.1](https://github.com/OpenHands/software-agent-sdk/releases/tag/v1.64.1), `5f1430ebbec30747efe0d0e5e041fb7be36d782e` | [MIT root license](https://github.com/OpenHands/software-agent-sdk/blob/v1.64.1/LICENSE). SDK/runtime comparison candidate. |
| LoopForge | [v0.4.3](https://github.com/Tencent/LoopForge/releases/tag/v0.4.3) | Product benchmark for agentic software delivery. Outside the v0.1 runtime. |

The licenses above cover the upstream repositories as indicated. Record notices and verify the license of each redistributed dependency, image, plugin or hosted feature separately before distribution. The project license remains open.

## Paperclip installation and early checks

Use a disposable Linux environment with Node.js `>=24.11.0`, `npm` and a free loopback port `3100`. The packaged CLI has its own dependencies. A source development checkout also needs the upstream `pnpm` requirement and the native runner prerequisites when enabled. Choose the packaged release for the application smoke test. Run as an unprivileged user. The configuration and embedded PostgreSQL database stay in the trial directory.

In a clean shell with no provider credentials, install and start the pinned release in the foreground:

```bash
trial_dir="$(mktemp -d)"
npm install --no-audit --no-fund --prefix "$trial_dir/cli" paperclipai@2026.1117.0
pc="$trial_dir/cli/node_modules/.bin/paperclipai"
"$pc" --version
"$pc" onboard --yes --bind loopback --no-install-service --data-dir "$trial_dir/state"
```

In a second shell in the same network namespace, run `curl --fail --show-error http://127.0.0.1:3100/api/health`. Record the HTTP status, health status, version and deployment mode. Check that the listener is limited to loopback and no host ports are published if using Docker. Stop the foreground process with `Ctrl-C` and verify the health port closes. For a rerun with existing state, use `"$pc" run --data-dir "$trial_dir/state"` in the original shell. Keep the test separate from existing installs and their credentials. For a complete restart check, query the service after restart and compare the locally saved state. [Pinned CLI commands](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/cli/src/index.ts) · [Upstream installation reference](https://docs.paperclip.ing/reference/cli/installation/)

### Observed smoke result · 2026-11-29

- Environment: Linux x86-64 container under Docker Desktop with WSL2, Docker Engine `29.9.3`, Node.js `24.22.3`, npm `11.19.1`, unprivileged `node` user, no host port published. Image: `node@sha256:873f586f3794f52281bd039bf02c048a0be08fde619338f9941bad1eb6b34530`.
- The npm CLI reported `2026.1117.0`. Registry integrity for the top-level package is `sha512-6ub0E6eZPIu75Sa8LT9nvCoHnYX1ntMu5RfvZY/wHwz0YUUT3uOxMzO/l/HIylGwvj8agh34YrMB0qg3RPhRaw==`. A fresh install resolves transitive dependencies. Keep the install lock in the trial environment if replay requires identical dependencies.
- Fresh onboarding returned HTTP `200` from `/api/health` and reported `status: ok`, `version: 2026.1117.0`, `deploymentMode: local_trusted`. A request to the container's non-loopback address was rejected. `SIGTERM` returned exit code `0` from the foreground supervisor and the loopback port closed.
- npm logged a transitive `uuid` deprecation and warnings about package install-script allowlisting. Those warnings did not prevent the application smoke test. Restart with saved state, an authenticated deployment, model-backed task execution and budget/approval enforcement require their own checks.

## Paperclip behavior and checks before provider use

| Area | Source-backed finding | Check in the trial |
|---|---|---|
| Application and storage | The packaged CLI can onboard an isolated state directory with embedded PostgreSQL and run on loopback. `/api/health` reports health and deployment details in local trusted mode. | Verify ready status, expected version, binding, clean stop and restart in the selected environment. [Onboarding](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/cli/src/commands/onboard.ts) · [Health route](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/routes/health.ts) |
| Agent adapter | `codex_local` runs Codex on its host and has separate managed agent state. On supported environments the default for a new Codex agent may be `paperclip_runner`; `--runner legacy` selects the classic path explicitly. | Start with classic Codex for this comparison. Record Codex CLI version, sandbox mode, allowed tools, effective working directory and assigned session. Test the environment before starting a paid task. [Codex adapter for this release](https://github.com/paperclipai/paperclip-docs/blob/main/docs/reference/adapters/codex.md) |
| Heartbeats and cancellation | The release exposes `POST /api/agents/:id/wakeup`, `GET /api/heartbeat-runs/:runId` and `POST /api/heartbeat-runs/:runId/cancel`. A wake policy determines which events can admit work; timer state is independent of assignment and manual wake controls. | Keep timer wakes off, verify one approved assignment wake, and record stop request, observed termination and cleanup separately. [Pinned agent routes](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/routes/agents.ts) |
| Permissions and approvals | Trusted-local is a single-operator loopback setting. Shared operation requires authenticated mode plus explicit principal/role checks. Upstream approvals and runtime tool permissions correspond to different actions. | Use synthetic data on loopback. Confirm agents cannot accept their own work or authorize tool expansion. Keep merge and publish credentials out of the trial. [Deployment presets](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/cli/src/config/server-bind.ts) · [Pinned agent routes](https://github.com/paperclipai/paperclip/blob/v2026.1117.0/server/src/routes/agents.ts) |
| Cost and budget | Paperclip documents hard-stop policies, reservations and handling unpriced usage. Running work can spend before a stop takes effect, and subscription usage can be reported at zero dollars despite consuming quota. | Specify currency and counting source, validate rejection of new work at the configured limit, and enforce provider, time and run limits independently where applicable. Record unknown usage explicitly. [Cost concepts](https://docs.paperclip.ing/guides/day-to-day/costs/) · [Subscription accounting](https://paperclip.ing/blog/how-paperclip-uses-your-claude-or-openai-subscription/) |

Version check, startup, task execution, and authorization/limits need separate evidence. The smoke procedure uses no provider credentials. Prefer a compatible local model with the same model and adapter across trial arms when it can meet the fixture. Billable operation needs an owner-selected credential and effective ceiling. A synthetic or replayed harness can test wiring without being counted as an AI-team result.

### Early Phase 1 observations

- A local `qwen3:8b` Ollama run responded without a paid credential. A separate Codex `--oss` probe returned a valid response with a model-metadata fallback. The Phase 1 fixture uses Paperclip's `process` adapter to confine the model to generated text and records this distinction from the native Codex path. Use the same adapter across comparison arms.
- An assignment already created a heartbeat run when a manual wake was requested. Paperclip deferred the second request during execution, then recorded follow-up runs for tasks left actionable without an agent comment. Track the first run and all follow-ups independently. Give each run its own artifact path and submit status and evidence before allowing subsequent work.
- An agent's `PATCH` combining comment and disposition received HTTP `422`. `POST /api/issues/:id/comments` accepted the same evidence via the run identity. Paperclip also rejected agent-authored `in_review` with no owned review path. Route the review to a human or a pending approval before using that transition and keep final acceptance under owner control.
- Cancelling the isolated test worker returned HTTP `200` and terminal `cancelled`. Its process exited and its output marker stopped changing. The independent Python replay rejected the direct model patch because it accepted `[true]`. See [Issue #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) for trial evidence.

## Archon interface plan

Use the binary and checksum for the selected OS from the pinned release. Use a fresh `ARCHON_HOME` and a local fixture with no publishing plugins. Define a checked-in workflow with local script nodes, declared inputs, a test exit result and an artifact. The pinned CLI supports `workflow run <name> --detach --json` for a structured launch acknowledgement, `workflow get <run-id> --json` for state, `workflow wait <run-id> --json` for transitions, `workflow artifacts <run-id> --json` for evidence and `workflow cancel <run-id> --json` for cancellation. Observe terminal state after cancellation. Use a fresh attempt on operator-approved replay and verify behavior after an ambiguous launch. Keep canonical deduplication in the adapter where an upstream lookup cannot recover a request. Validate the [Phase 2 cases](roadmap.md#phase-2--archon-sop-comparison-issue-3) before adoption. [Pinned CLI reference](https://github.com/coleam00/Archon/blob/v0.17.1/packages/docs-web/src/content/docs/reference/cli.md) · [Pinned workflow syntax](https://github.com/coleam00/Archon/blob/v0.17.1/packages/docs-web/src/content/docs/reference/workflow-language.md)

## OpenHands interface plan

Use Python `>=3.12` and pin `openhands-sdk`, `openhands-tools` and `openhands-workspace` to `1.64.1` as needed. The registry resolved `ghcr.io/openhands/agent-server:1.64.1-python` to index `sha256:1f8b6ea3e45da7433d6de7bc7f1e9b885a4888837b02a63a13d9fddec89b1772`. The selected `linux/amd64` manifest is `sha256:a0b0038a7ecd4d3f0fb8b5e4dcacaf1c0a01e53db5a7393290db19c1466756cb`. Use the platform digest and record it with the SDK and agent server API versions.

Use a fresh remote workspace with the fixture inside it. `DockerWorkspace` publishes the main port on host loopback in this release and accepts explicit mounts and forwarded variables. Keep mounts empty, forward only the scoped session key, disable optional extra ports and verify the bind. Validate `X-Session-API-Key` on protected endpoints and use the authenticated SDK client for conversation and file operations. Collect artifacts before teardown. `RemoteConversation.pause()` is reversible and `interrupt()` requests an interruption. Confirm final state and container removal separately. Validate the [Phase 3 cases](roadmap.md#phase-3--openhands-runtime-comparison-issue-4) before adoption. [Pinned SDK metadata](https://github.com/OpenHands/software-agent-sdk/blob/v1.64.1/openhands-sdk/pyproject.toml) · [Docker workspace](https://github.com/OpenHands/software-agent-sdk/blob/v1.64.1/openhands-workspace/openhands/workspace/docker/workspace.py) · [Remote conversation](https://github.com/OpenHands/software-agent-sdk/blob/v1.64.1/openhands-sdk/openhands/sdk/conversation/impl/remote_conversation.py) · [Agent server API](https://github.com/OpenHands/software-agent-sdk/releases/download/v1.64.1/openapi.json)

## Trial record

Record version and runtime identity, input/base revision, enabled permissions, command or API path, expected and observed status, evidence digest or link, timing, usage source, cleanup result and remaining gap. For an integration decision, also record the direct baseline and the reason to adopt or defer.

## v0.1 evaluation and decisions

The following results cover isolated local trials on 2026-11-29. The fixture used synthetic JSON inputs and base revision `d36d315a06f05cb770130e071227e61589289901`.

| Trial | Result | Implication |
|---|---|---|
| Paperclip, Ollama and direct agent | `qwen3:8b` generated a patch that accepted `[true]`. Independent replay rejected it. | Require deterministic tests even when an agent reports success. |
| Paperclip, two teams | Initial submissions expected positional input. First revisions still accepted `[true]`. Both final patches passed independent replay after targeted test feedback. One model reviewer still objected to a passing patch. The fixture operator recorded the override against the tested digest. | Track exact artifacts and retain both model verdict and independent test evidence. The run is a feasibility result with operator intervention. |
| Paperclip, authority and stop | Agent tokens received HTTP `403` attempting both approvals. The approvals stayed pending until the fixture operator acted. A separate cancelled worker exited without further writes. | Keep acceptance with the owner, and observe process stop separately from a stop request. |
| Archon | Two passing patches produced tests and a review marker. The failing direct patch produced tests and skipped the downstream marker. Paperclip recorded the task/run/digest correlation. The duplicate detached launch returned a separate pending run. Explicit cancellation stopped the active process. | Defer adding Archon to this fixture. The direct verifier caught the same defect and a future adapter must enforce replay protection. |
| OpenHands | Two network-disabled containers, with no host mounts or published ports, rejected missing and invalid keys and returned distinct workspace artifacts with valid keys. Each could read its own synthetic file outside its task checkout. Both containers were removed after testing. | Defer OpenHands. Checkout containment is an adoption gate. Verify a restrictive filesystem and artifact boundary before a model-backed comparison. |

The two team trials each took `813 s` from the first recorded heartbeat to the synthetic operator decision, including diagnostics, adapter fixes and review. External model charges were USD `0` on local Ollama. This figure excludes local compute and operator effort. The tests used Paperclip's process adapter with a fixed local model, not a production inference credential. Full evidence and experiment limits are recorded in [Paperclip POC #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2), [Archon #3](https://github.com/AppleEggX/AI-Workforce-OS/issues/3) and [OpenHands #4](https://github.com/AppleEggX/AI-Workforce-OS/issues/4).


## Local model follow-up

Replayed the [Issue #2 fixture](../experiments/local-model-replay/README.md) on 2026-11-29 using local `qwen3.5:4b` on Ollama `0.40.19`. Model SHA-256 was `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. The runner captured each source artifact and tested it against the original 17 cases in a network-disabled container.

| Condition | Passed | Observation |
|---|---:|---|
| Historical direct `qwen3:8b` | 0/1 | Accepted `[true]`. The earlier run used a different Ollama version. |
| `qwen3.5:4b`, first response | 0/3 | All three seeds produced identical source and failed on `[true]`. |
| `qwen3.5:4b`, one verifier-guided retry | 3/3 | All three revisions explicitly reject `bool`. The retry received the previous source and failing case name. |

The paired runs used seeds 81, 82 and 83 at temperature zero with thinking disabled. Each took 7.48–7.54 seconds of Ollama time while warm, excluding verifier time. The initial source hash was `437b009ca35cb35c1840809c2564fd22c716af99694f24d2469565fd3868e075`. The revised source hash was `56fe3872e81c23efd7eaf657aa7d67db7f4d09ee74e11bc45d1a4207c56c9235`.

This is one synthetic direct-execution fixture with identical outputs across seeds. It supports testing a single verifier-guided retry in the Paperclip workflow before owner review. The team, authorization and cancellation evidence remains under [Issue #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2).

## Paperclip assignment and review pilot

On 2026-11-29, a disposable Windows loopback instance of Paperclip `2026.1117.0` assigned the synthetic [Issue #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2) exercise to the [process worker](../experiments/local-model-replay/README.md#paperclip-assignment-pilot). The worker called local `qwen3.5:4b` through Ollama and verified candidates in the offline Linux container.

- Assignment run `28ffca79-3f65-426b-9ca4-b7955e63db4a` rejected the first output on `[true]` and passed all 17 cases after one repair. Paperclip recorded the run as `succeeded` and the issue as `in_review` after 16.83 seconds.
- Approval `b8eaa763-7a60-4a77-8df4-4b2abfe5a2db` remained `pending`. Its payload linked the assignment run, task, test log and patch SHA-256 `fbf7bda9fec9e0d92f077546de83db4abee09a13c957bd7c9c1ca94e13312296`. The operator independently applied the patch to an empty checkout and verified the candidate SHA-256.
- The unavailable-verifier trial used a nonexistent WSL distribution. Paperclip recorded run `76bda612-3705-483e-a94c-0c379a074374` as `failed` and its issue as `blocked`, with a failure comment and zero pending approvals for that trial.
- The first Windows run did produce a pending approval after successful verification, but its heartbeat ended `interrupted`. WSL wrote stderr with NUL bytes during the verifier preflight. The Paperclip log showed PostgreSQL error `22021` during persistence. Capturing and cleaning the diagnostic stream before writing it fixed that failure in the rerun.

The measured path ends at the owner's pending approval. A real repository task should use its own pinned base and independent tests, and the owner should review the corresponding run and exact patch digest.

## First repository task

The 2026-11-30 trial assigned [Issue #5](https://github.com/AppleEggX/AI-Workforce-OS/issues/5) through Paperclip `2026.1117.0` on Windows loopback. A process agent used a disposable checkout with no remotes at `5ab52c4e79f9f18782321c35f57ea9e1cfc7f6e8`, with local `qwen3.5:4b` on Ollama `0.40.19` and no billable adapter. The model digest matched the local model follow-up above.

| Run | Result |
|---|---|
| `53e01178-305c-4002-8f7c-660d3eeebe8e` | Both full-source responses hit the 1,500-token output limit. No patch passed. |
| `023e26a1-1f12-411c-95b4-7cd287dda0c0` | A shorter prompt returned complete files. The verifier rejected the first for a missing fixture directory and the revision for an undefined module reference. |
| `e282b6de-111c-4ec3-8b06-f73c1586697c` | The operator supplied the fixture and mocks. Both generated assertion blocks incorrectly treated `assert_not_called()` as returning a truth value. |
| `f43b1fd7-3a6b-4598-bce2-01af900fca61` | The operator explicitly identified that mock error in the instruction. The model completed the assertion block, and the worker submitted the combined file for review. |

The final run took 15.27 seconds from setup to observed handoff, excluding the earlier runs, prompt adjustments and independent review. Paperclip recorded `succeeded`, set the issue to `in_review`, and linked pending approval `dda4a1f0-1c88-40d6-a47c-964bd493badc`. The operator separately applied the exact patch to a clean checkout at the stated base and repeated both checks in the pinned network-disabled verifier. The verifier mounted only the script and test read-only, with temporary scratch space inside the container.

| Verification | Outcome | Independent log SHA-256 |
|---|---|---|
| Existing guard | One test passed, exit `0`. | `3096dba69e3b94999387047ad156cded08107310fe94d7d0c327845a836150a3` |
| Only the suffix condition removed in a disposable copy | One test failed at the mocked inference boundary, exit `1`. | `a523f8c4df14fec847d503209f653106733756c0a49868731effa811f069a1be` |

The submitted patch SHA-256 was `78afb9c684818696798feb324e7bac7b5eb4a6655d260fbf25fb77edcd0dd09f`. The test file SHA-256 was `38bcc8d82af02f3602f3a04b0663bb0d74e3d7d368cc205132e10a4edf913c4a`. Both correspond to the sole file added in `df65930782fc7060bba64f2a65ccede33dce2fb9`. Reproduce the checks using the [focused test instructions](../experiments/local-model-replay/README.md#cloud-tag-regression-test).

This demonstrates an operator-assisted handoff for one repository change. The first three runs did not produce an acceptable submission, and the final run depended on an operator-supplied fixture and targeted feedback. The trial leaves acceptance with the owner and provides no time-savings estimate. After recording the pending approval, the operator stopped the trial instance and confirmed that its API and database listeners had closed.
