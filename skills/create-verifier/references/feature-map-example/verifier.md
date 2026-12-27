---
name: verify-shelf
description: Check the Shelf CLI against its borrowing rules, including duplicate requests and persistence across processes.
---

# Verify Shelf

Run the shell blocks in order from the checkout root in a fresh POSIX shell. Each invocation starts a new process. Keep the proof directory outside the collection so it survives cleanup.

```sh
set -eu
proof=$(mktemp -d)
printf 'Evidence in %s\n' "$proof"
git rev-parse HEAD > "$proof/revision"
git status --short > "$proof/changes"
git hash-object shelf.py > "$proof/source"
pwd
cat "$proof/revision" "$proof/changes" "$proof/source"
work=$(mktemp -d)
trap 'rm -f "$work/loans.json" && rmdir "$work"' EXIT
shelf() { SHELF_HOME="$work" python3 ./shelf.py "$@"; }
shelf list > "$proof/initial"
cat "$proof/initial"
```

Confirm the path, revision and local changes match the candidate. The initial list must be `[]`. Stop on a wrong checkout or unusable store and report the check as inconclusive.

Follow a [mapped journey](features/README.md). Save the commands, expectations and verdict alongside the output. Exit this shell to remove the temporary collection. Confirm the evidence remains readable from the printed path.
