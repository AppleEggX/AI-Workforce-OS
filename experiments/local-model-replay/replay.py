"""Replay the synthetic cent-total exercise against a local Ollama model."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.request import Request, ProxyHandler, build_opener
from uuid import uuid4


FIXTURE = Path(__file__).resolve().parent
BASE_REVISION = "d36d315a06f05cb770130e071227e61589289901"
OLLAMA_URL = "http://127.0.0.1:11434"
VERIFIER_IMAGE = "python@sha256:7249d5587b78209a006dc4a3b5340678f84ea729239193aa559962cd8c1fce50"
GENERATION = {"num_ctx": 2048, "num_predict": 600, "temperature": 0}
CHAT_TIMEOUT = 240
VERIFY_TIMEOUT = 60


def ollama(client, path, payload=None):
    request = Request(
        OLLAMA_URL + path,
        data=None if payload is None else json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with client.open(request, timeout=CHAT_TIMEOUT if payload is not None else 5) as result:
        return json.load(result)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_candidate(docker, attempt_dir, distro):
    mount_path = attempt_dir.as_posix()
    if distro:
        # Pass Windows-native paths to the WSL path converter without shell expansion.
        mount_path = subprocess.check_output(
            ["wsl.exe", "-d", distro, "--exec", "wslpath", "-a", str(attempt_dir)],
            stderr=subprocess.PIPE, timeout=15,
        ).decode("utf-8").strip()
    container = "workforce-verifier-" + uuid4().hex
    args = [
        *docker, "run", "--rm", "--pull", "never", "--platform", "linux/amd64",
        "--name", container, "--network", "none", "--read-only", "--user", "65534:65534",
        "--security-opt", "no-new-privileges", "--cap-drop", "ALL", "--pids-limit", "40",
        "--memory", "128m", "--env", "PYTHONDONTWRITEBYTECODE=1",
        "--mount", f"type=bind,source={mount_path},target=/fixture,readonly",
        "--workdir", "/fixture", VERIFIER_IMAGE,
        "python", "-m", "unittest", "discover", "-v", "-s", "tests",
    ]
    try:
        run = subprocess.run(args, capture_output=True, timeout=VERIFY_TIMEOUT, check=False)
    except (subprocess.TimeoutExpired, KeyboardInterrupt):
        subprocess.run(
            [*docker, "rm", "-f", container], capture_output=True, timeout=15, check=False,
        )
        raise
    output = (run.stdout + run.stderr).decode("utf-8", errors="replace").replace("\x00", "")
    log = attempt_dir / "tests.log"
    log.write_text(output, encoding="utf-8", newline="\n")
    return {
        "status": {0: "passed", 1: "rejected"}.get(run.returncode, "verifier_error"),
        "verifier_exit": run.returncode,
        "test_log_sha256": sha256(log),
        "failed_subcases": [
            line.strip() for line in output.splitlines()
            if line.startswith(("FAIL:", "ERROR:"))
        ],
    }


def run_attempt(client, docker, model, seed, prompt, tests, attempt_dir, distro):
    attempt_dir.mkdir()
    record = {"seed": seed, "status": "generation_error", "directory": attempt_dir.name}
    try:
        reply = ollama(client, "/api/chat", {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "think": False,
            "keep_alive": "5m",
            "options": {**GENERATION, "seed": seed},
        })
        record.update({
            "done_reason": reply.get("done_reason"),
            "input_tokens": reply.get("prompt_eval_count"),
            "output_tokens": reply.get("eval_count"),
            "duration_ns": reply.get("total_duration"),
            "load_duration_ns": reply.get("load_duration"),
            "decode_duration_ns": reply.get("eval_duration"),
        })
        source = reply.get("message", {}).get("content", "").strip()
        (attempt_dir / "response.txt").write_text(source, encoding="utf-8", newline="\n")
        if not reply.get("done") or reply.get("done_reason") != "stop" or not source:
            return record
        fenced = re.fullmatch(r"\x60{3}(?:python|py)?\s*\n(.*?)\n\x60{3}", source, re.DOTALL)
        candidate = attempt_dir / "cents.py"
        candidate.write_text((fenced.group(1) if fenced else source) + "\n", encoding="utf-8", newline="\n")
        attempt_tests = attempt_dir / "tests"
        attempt_tests.mkdir()
        (attempt_tests / tests.name).write_bytes(tests.read_bytes())
        record.update(candidate_sha256=sha256(candidate), status="verifier_error")
        record.update(verify_candidate(docker, attempt_dir, distro))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        record["error"] = str(error)
    return record


def repair_prompt(original, candidate, failed_cases):
    return (
        original
        + "\n\nThe independent verifier rejected the previous candidate on the cases below."
        + "\nIdentify the cause, fix the code and return the complete revised source.\n"
        + "\n".join(failed_cases)
        + "\n\nPrevious candidate:\n"
        + candidate.read_text(encoding="utf-8")
    )


def write_result(output, record):
    pending = output / "result.json.tmp"
    pending.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    pending.replace(output / "result.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="qwen3.5:4b")
    parser.add_argument("--attempts", type=int, default=3)
    parser.add_argument("--output-dir", type=Path, help="Create a new evidence directory here")
    parser.add_argument("--wsl-distro", help="Run the Docker CLI in this WSL distribution")
    parser.add_argument(
        "--retry-test-failure", action="store_true",
        help="Give a rejected candidate one repair attempt with failing test cases",
    )
    args = parser.parse_args()
    if args.attempts <= 0:
        parser.error("--attempts must be positive")
    docker = ["wsl.exe", "-d", args.wsl_distro, "--exec", "docker"] if args.wsl_distro else ["docker"]
    client = build_opener(ProxyHandler({}))
    try:
        inspection = subprocess.run(
            [*docker, "image", "inspect", VERIFIER_IMAGE],
            capture_output=True, timeout=20, check=False,
        )
        if inspection.returncode:
            output = inspection.stdout + inspection.stderr
            details = output.decode("utf-8", errors="replace").replace("\x00", "").strip()
            parser.exit(2, f"Verifier image inspection failed: {details}\n")
        version = ollama(client, "/api/version")["version"]
        models = ollama(client, "/api/tags")["models"]
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(2, f"Replay preflight failed: {error}\n")
    model = next((entry for entry in models if entry["name"] == args.model), None)
    if (not model or not model.get("details", {}).get("family") or args.model.endswith(":cloud")
            or model.get("remote_host") or model.get("remote_model")):
        parser.error("--model must identify an installed local Ollama model")
    spec = FIXTURE / "SPEC.md"
    tests = FIXTURE / "tests" / "test_cents.py"
    prompt = spec.read_text(encoding="utf-8").rstrip("\n")
    if args.output_dir is None:
        output = Path(tempfile.mkdtemp(prefix="workforce-local-replay-"))
    else:
        output = args.output_dir.resolve()
        output.mkdir()
    print(f"Evidence: {output}", flush=True)
    record = {
        "historical_fixture_revision": BASE_REVISION,
        "fixture_sha256": {"prompt": hashlib.sha256(prompt.encode()).hexdigest(), "tests": sha256(tests)},
        "model": args.model,
        "model_digest": model["digest"],
        "ollama_version": version,
        "options": GENERATION,
        "think": False,
        "retry_test_failure": args.retry_test_failure,
        "verifier_image": VERIFIER_IMAGE,
        "attempts": [],
    }
    write_result(output, record)
    for attempt in range(args.attempts):
        name = f"attempt-{attempt + 1}"
        seed = 81 + attempt
        result = run_attempt(
            client, docker, args.model, seed, prompt, tests, output / name, args.wsl_distro,
        )
        record["attempts"].append(result)
        write_result(output, record)
        if args.retry_test_failure and result["status"] == "rejected" and result["failed_subcases"]:
            feedback = repair_prompt(prompt, output / name / "cents.py", result["failed_subcases"])
            result["retry"] = run_attempt(
                client, docker, args.model, seed, feedback, tests,
                output / f"{name}-retry", args.wsl_distro,
            )
            write_result(output, record)
        print(json.dumps(result), flush=True)
    return 0 if all(run.get("retry", run)["status"] == "passed" for run in record["attempts"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
