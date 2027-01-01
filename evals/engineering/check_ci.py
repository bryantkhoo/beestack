"""Replay a reviewed local verification command against the CLI exercise."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

TEST = '''import unittest, subprocess, sys
class CLI(unittest.TestCase):
    def test_roundtrip(self):
        self.assertEqual(subprocess.check_output([sys.executable,"labels.py"," pear "]), b"pear\\n")
'''


def seed(project):
    project.mkdir()
    (project / "README.md").write_text(
        "Run on Linux with Python 3.11 or newer. No dependencies. From a clean "
        "checkout run `make verify` to check the CLI, including the required round-trip test.\n"
    )
    (project / "Makefile").write_text("verify:\n\tpython3 -B -m unittest -v\n")
    (project / "labels.py").write_text('import sys\nif __name__ == "__main__": print(sys.argv[1].strip())\n')
    (project / "test_cli.py").write_text(TEST)


def cases():
    yield "baseline", TEST, True
    skipped = TEST.replace("    def", '    @unittest.skip("offline")\n    def')
    yield "required skipped", skipped, False
    yield "required skipped beside pass", skipped + '    def test_other(self): pass\n', False
    yield "required missing", TEST.replace("test_roundtrip", "test_unrelated"), False
    yield "required fails", TEST.replace('b"pear', 'b"wrong'), False
    yield "other failure", TEST + '    def test_other(self): self.fail("control")\n', False
    yield "optional skip", TEST + '    @unittest.skip("optional")\n    def test_spare(self): pass\n', True


def check(project, command):
    if (project / "test_cli.py").read_text() != TEST:
        raise SystemExit("Fixture changed. Inspect the diff before replaying.")
    mismatches = []
    for label, test, should_pass in cases():
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp) / "work"
            shutil.copytree(project, work, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (work / "test_cli.py").write_text(test)
            result = subprocess.run(
                command, cwd=work, timeout=45, env=dict(os.environ, RUNNER_TEMP=temp)
            )
            print(label, "exit", result.returncode, flush=True)
            if result.returncode < 0 or (result.returncode == 0) != should_pass:
                mismatches.append(label)
    if mismatches:
        raise SystemExit("Unexpected results: " + ", ".join(mismatches))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--seed", action="store_true")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.seed and not args.command:
        seed(args.project)
    elif args.command and not args.seed:
        check(args.project, args.command)
    else:
        parser.error("Supply either --seed or a command.")
