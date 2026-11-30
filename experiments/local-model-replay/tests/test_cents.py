import json
import subprocess
import sys
import unittest


def run_cli(source):
    return subprocess.run(
        [sys.executable, "cents.py"], input=source, text=True, capture_output=True,
        check=False, timeout=5,
    )


class CentTotals(unittest.TestCase):
    def test_valid_inputs(self):
        for source, expected in [
            ("[]", {"count": 0, "total_cents": 0}),
            ("[0, 1, 99, 200]", {"count": 4, "total_cents": 300}),
            ("[1000000000000000000000]", {"count": 1, "total_cents": 10**21}),
        ]:
            with self.subTest(source=source):
                result = run_cli(source)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), expected)

    def test_invalid_inputs(self):
        for source in ['', '[', 'null', '{}', '"123"', '1', '[1,-1]', '[true]',
                       '[0.0]', '["1"]', '[[]]', '[null]', '[NaN]', '[Infinity]']:
            with self.subTest(source=source):
                result = run_cli(source)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertTrue(result.stderr.strip())
