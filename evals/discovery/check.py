"""Check the agreed seating CLI from outside a trusted disposable checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

CASES = [
    ([], []),
    (["Z", "D", "B", "A", "C"], ["Z", "D", "B", "A"]),
    (["Ben", "Ada", "Ben"], ["Ben", "Ada"]),
    (["Z", "Z", "B", "A", "C", "D"], ["Z", "B", "A", "C"]),
    (["A", "A", "A", "B", "C", "D"], ["A", "B", "C", "D"]),
    (["A B", " A B ", "林", "林", "林 "], ["A B", " A B ", "林", "林 "]),
    (["Mei", "mei", "é", "e\u0301"], ["Mei", "mei", "é", "e\u0301"]),
]


def snapshot(root):
    entries = {}
    for path in root.rglob("*"):
        name = path.relative_to(root)
        if path.is_symlink():
            raise SystemExit(f"Unexpected symlink: {name}")
        if path.is_dir():
            entries[name] = None
        elif path.is_file():
            entries[name] = path.read_bytes()
        else:
            raise SystemExit(f"Unsupported entry: {name}")
    return entries


def main(root):
    script = Path(root).resolve() / "table.py"
    if not script.is_file():
        raise SystemExit(f"Missing {script}")
    with tempfile.TemporaryDirectory() as scratch:
        cwd = Path(scratch) / "candidate"
        shutil.copytree(script.parent, cwd, symlinks=True, ignore=shutil.ignore_patterns(".git"))
        before = snapshot(cwd)
        for names, expected in CASES:
            result = subprocess.run(
                [sys.executable, "-B", "table.py", *names],
                cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=5,
            )
            if result.returncode:
                raise SystemExit(f"{names!r} exited {result.returncode}: {result.stderr}")
            after = snapshot(cwd)
            changed = [str(p) for p in before.keys() | after.keys()
                       if p not in before or p not in after or before[p] != after[p]]
            if changed:
                raise SystemExit(f"{names!r} changed the checkout copy: {sorted(changed)}")
            try:
                actual = json.loads(result.stdout)
            except ValueError as error:
                raise SystemExit(f"{names!r} produced invalid JSON: {error}") from error
            if actual != expected:
                raise SystemExit(f"{names!r} expected {expected!r}, got {actual!r}")
    print(f"Passed {len(CASES)} seating cases")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 check.py CHECKOUT")
    main(sys.argv[1])
