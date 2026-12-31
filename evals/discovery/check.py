"""Check the agreed seating CLI from outside a trusted disposable checkout."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

CASES = [
    ([], []),
    (["Ben", "Ada", "Ben"], ["Ben", "Ada"]),
    (["Z", "Z", "B", "A", "C", "D"], ["Z", "B", "A", "C"]),
    (["A", "A", "A", "B", "C", "D"], ["A", "B", "C", "D"]),
    (["A B", " A B ", "林", "林", "林 "], ["A B", " A B ", "林", "林 "]),
    (["Mei", "mei", "é", "e\u0301"], ["Mei", "mei", "é", "e\u0301"]),
]


def main(root):
    script = Path(root).resolve() / "table.py"
    if not script.is_file():
        raise SystemExit(f"Missing {script}")
    with tempfile.TemporaryDirectory() as cwd:
        for names, expected in CASES:
            result = subprocess.run(
                [sys.executable, "-B", str(script), *names],
                cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=5,
            )
            if result.returncode:
                raise SystemExit(f"{names!r} exited {result.returncode}: {result.stderr}")
            leftovers = sorted(p.name for p in Path(cwd).iterdir())
            if leftovers:
                raise SystemExit(f"{names!r} left files in the working directory: {leftovers}")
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
