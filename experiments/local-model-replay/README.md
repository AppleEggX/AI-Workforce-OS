# Local model replay

The replay exercises the synthetic cent-total CLI from [Issue #2](https://github.com/AppleEggX/AI-Workforce-OS/issues/2). It submits the original prompt to a locally installed Ollama model, saves each first response, and runs the original 17 cases in the pinned Python image.

## Run

Start Ollama with `qwen3.5:4b` installed and Docker available. Pull the verifier image once if it is missing.

```bash
docker pull --platform linux/amd64 python@sha256:7249d5587b78209a006dc4a3b5340678f84ea729239193aa559962cd8c1fce50
python experiments/local-model-replay/replay.py
```

In PowerShell with Docker in the Ubuntu WSL distribution, use the following command.

```powershell
python experiments/local-model-replay/replay.py --wsl-distro Ubuntu
```

Each attempt starts a fresh chat request with a 2,048-token context, a 600-token output cap, thinking disabled, and temperature zero. The default seeds are 81, 82 and 83. Use `--attempts 1` to replay only the seed used in the historical direct control. Each verifier container has networking disabled and receives a read-only mount of only the disposable attempt directory.

Add `--retry-test-failure` to give a candidate rejected by the verifier one revision from its previous source and the failing case names. The evidence preserves the first result and the retry separately. The retry mode succeeds when every final candidate passes.

The printed evidence directory contains `result.json`, the raw candidate responses and the test logs. The result records the model digest, Ollama version, fixture hashes, timings, test exits and candidate hashes. The command returns zero when every candidate passes its final verification. Owner acceptance and the Paperclip workflow are evaluated through their separate gates.

## Paperclip assignment pilot

Start a fresh loopback-only Paperclip `2026.1117.0` instance with the [pinned setup](../../docs/research.md#paperclip-installation-and-early-checks). Create a synthetic company, goal and backlog issue. Configure a `process` agent with the absolute host Python executable as its command and an empty disposable working directory.

Pass these arguments to the process agent in order.

```text
<absolute path to paperclip_gate.py> <company UUID> <issue UUID> <existing evidence root>
```

Append `--wsl-distro Ubuntu` when the Docker verifier runs in WSL. Set a process timeout that accommodates two generation requests and two verifier runs. The measured Windows trial used 670 seconds, disabled interval wakes and allowed one concurrent run.

Assign the issue to the agent. The assignment creates a heartbeat run and supplies `PAPERCLIP_RUN_ID` and its scoped `PAPERCLIP_API_KEY`. The worker writes one evidence directory named after the heartbeat run. It removes Paperclip credentials from the local replay process environment.

After the independent verifier passes, the worker prepares `candidate.patch`, checks the candidate and test log hashes, and requests a pending board approval tied to the task, run and patch digest. The issue moves to `in_review`. When generation or verification fails, the worker reports the failure, returns a nonzero exit and leaves disposition to Paperclip's run handling. The owner checks the heartbeat status, patch hash and verifier evidence before resolving any approval.

See the [measured assignment trial](../../docs/research.md#paperclip-assignment-and-review-pilot) for evidence and limits.

## Cloud-tag regression test

Run the focused test from the repository root with Python 3.11 or later. It uses mocked Docker and Ollama calls and needs no running services.

```bash
python -m unittest discover -v -s experiments/local-model-replay/tests -p test_replay_model_guard.py
```

The test selects a synthetic installed tag ending in `:cloud`. It checks exit code 2, the CLI diagnostic, the two metadata calls and the absence of a generation attempt.

To check that the test detects removal of the guard, use a disposable checkout of the same revision. In that checkout, remove only ` or args.model.endswith(":cloud")` from `experiments/local-model-replay/replay.py` and repeat the command. Expect one failure with `AssertionError: forbidden inference reached`. The rest of the model validation stays in place, and the mutation is confined to the disposable checkout.

See the [first repository task](../../docs/research.md#first-repository-task) for the Paperclip run, review evidence and scope.
