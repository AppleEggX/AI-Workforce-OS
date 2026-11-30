"""Run the offline-verified cent-total fixture from a Paperclip process agent."""

import argparse
from difflib import unified_diff
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.request import ProxyHandler, Request, build_opener
from uuid import UUID

from replay import sha256


PAPERCLIP_API = "http://127.0.0.1:3100/api"
REPLAY = Path(__file__).with_name("replay.py")


def paperclip(client, token, method, path, body):
    request = Request(
        PAPERCLIP_API + path,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method=method,
    )
    with client.open(request, timeout=15) as result:
        return json.load(result)


def review_patch(candidate, patch):
    diff = unified_diff(
        [], candidate.read_text(encoding="utf-8").splitlines(keepends=True),
        fromfile="/dev/null", tofile="b/cents.py",
    )
    patch.write_text(
        "diff --git a/cents.py b/cents.py\nnew file mode 100644\n" + "".join(diff),
        encoding="utf-8", newline="\n",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("company_id", type=UUID)
    parser.add_argument("issue_id", type=UUID)
    parser.add_argument("output_root", type=Path)
    parser.add_argument("--wsl-distro", help="Run the verifier's Docker CLI in this WSL distribution")
    args = parser.parse_args()

    token = os.environ["PAPERCLIP_API_KEY"]
    run_id = str(UUID(os.environ["PAPERCLIP_RUN_ID"]))
    output = args.output_root.resolve() / run_id
    replay_args = [
        sys.executable, str(REPLAY), "--attempts", "1", "--retry-test-failure",
        "--output-dir", str(output),
    ]
    if args.wsl_distro:
        replay_args += ["--wsl-distro", args.wsl_distro]
    replay_env = {key: value for key, value in os.environ.items()
                  if not key.upper().startswith("PAPERCLIP_")}
    replay = subprocess.run(replay_args, env=replay_env, check=False)
    record_path = output / "result.json"
    client = build_opener(ProxyHandler({}))
    issue_path = f"/issues/{args.issue_id}"

    if replay.returncode != 0 or not record_path.is_file():
        paperclip(client, token, "POST", issue_path + "/comments", {
            "clientRequestId": run_id,
            "body": f"Independent verification did not pass for run {run_id}. Replay exit {replay.returncode}.",
        })
        return 1

    record = json.loads(record_path.read_text(encoding="utf-8"))
    first, = record["attempts"]
    final = first.get("retry", first)
    if final["status"] != "passed" or final["verifier_exit"] != 0:
        raise ValueError("Replay exited successfully without a passing verifier record")
    verified = output / final["directory"]
    candidate = verified / "cents.py"
    test_log = verified / "tests.log"
    if sha256(candidate) != final["candidate_sha256"] or sha256(test_log) != final["test_log_sha256"]:
        raise ValueError("The candidate or test log no longer matches the verifier record")
    patch = output / "candidate.patch"
    review_patch(candidate, patch)

    evidence = {
        "runId": run_id,
        "issueId": str(args.issue_id),
        "baseRevision": record["historical_fixture_revision"],
        "firstStatus": first["status"],
        "retryUsed": "retry" in first,
        "verifiedExit": final["verifier_exit"],
        "patchSha256": sha256(patch),
        "candidateSha256": final["candidate_sha256"],
        "testLogSha256": final["test_log_sha256"],
        "model": record["model"],
        "modelDigest": record["model_digest"],
    }
    approval = paperclip(client, token, "POST", f"/companies/{args.company_id}/approvals", {
        "type": "request_board_approval",
        "issueIds": [str(args.issue_id)],
        "payload": {
            "title": "Review independently verified cent-total patch",
            "description": "Check the synthetic patch and independent test evidence.",
            **evidence,
        },
    })
    if approval.get("status") != "pending":
        raise ValueError("Paperclip did not return a pending owner approval")
    paperclip(client, token, "POST", issue_path + "/comments", {
        "clientRequestId": run_id,
        "body": (f"The verifier passed for run {run_id}. Patch SHA-256 {evidence['patchSha256']}. "
                 f"Owner approval {approval['id']} is pending. Evidence directory {run_id}."),
    })
    paperclip(client, token, "PATCH", issue_path, {"status": "in_review"})
    print(json.dumps({**evidence, "approvalId": approval["id"]}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
