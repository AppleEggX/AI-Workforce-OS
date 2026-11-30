"""Regression coverage for the local replay model check."""

from contextlib import redirect_stderr
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import ANY, call, patch


spec = spec_from_file_location(
    "local_model_replay", Path(__file__).resolve().parents[1] / "replay.py",
)
replay = module_from_spec(spec)
spec.loader.exec_module(replay)


class ReplayModelGuardTest(unittest.TestCase):
    def test_cloud_tag_is_rejected_before_inference(self):
        with TemporaryDirectory() as temp_dir:
            fixture = Path(temp_dir)
            (fixture / "SPEC.md").write_text("synthetic prompt", encoding="utf-8")
            (fixture / "tests").mkdir()
            (fixture / "tests" / "test_cents.py").touch()
            tag = "fixture:cloud"
            argv = [
                "replay.py", "--model", tag, "--attempts", "1",
                "--output-dir", str(fixture / "output"),
            ]
            stderr = StringIO()
            with (
                patch.object(sys, "argv", argv),
                patch.object(replay, "FIXTURE", fixture),
                patch.object(replay.subprocess, "run") as docker,
                patch.object(replay, "ollama") as ollama,
                patch.object(
                    replay, "run_attempt", side_effect=AssertionError("forbidden inference reached"),
                ) as inference,
                redirect_stderr(stderr),
            ):
                docker.return_value.returncode = 0
                ollama.side_effect = [
                    {"version": "0.fixture"},
                    {"models": [{
                        "name": tag,
                        "digest": "synthetic-digest",
                        "details": {"family": "fixture"},
                    }]},
                ]
                with self.assertRaises(SystemExit) as cm:
                    replay.main()
                self.assertEqual(cm.exception.code, 2)
                self.assertIn('--model must identify an installed local Ollama model', stderr.getvalue())
                self.assertEqual(ollama.call_args_list, [call(ANY, '/api/version'), call(ANY, '/api/tags')])
                inference.assert_not_called()
