"""Run with python3 -m unittest discover -s evals/discovery from the repository root."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).with_name("check.py").resolve()
APP = """import json, sys
from pathlib import Path
limit = int(Path("capacity.txt").read_text())
names = sys.argv[1:]
seated = list(dict.fromkeys(names))[:limit]
print(json.dumps(seated))
"""


class CheckerTests(unittest.TestCase):
    def run_case(self, code):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "table.py").write_text(code, encoding="utf-8")
            capacity = root / "capacity.txt"
            capacity.write_text("4")
            result = subprocess.run(
                [sys.executable, str(CHECK), folder],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(capacity.read_text(), "4")
            self.assertEqual(sorted(p.name for p in root.iterdir()), ["capacity.txt", "table.py"])
            return result

    def test_supporting_file(self):
        result = self.run_case(APP)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_distinct_fast_path_skips_limit(self):
        result = self.run_case(APP.replace("seated = ", "seated = names if len(set(names)) == len(names) else "))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("expected", result.stderr)

    def test_truncation_before_deduplication(self):
        result = self.run_case(APP.replace("argv[1:]", "argv[1:6]"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("expected", result.stderr)

    def test_new_file(self):
        self.assert_write_detected("seats.json")

    def test_modified_file(self):
        self.assert_write_detected("capacity.txt")

    def assert_write_detected(self, name):
        result = self.run_case(APP + f"Path({name!r}).write_text('5')\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("changed the checkout copy", result.stderr)
        self.assertIn(name, result.stderr)
