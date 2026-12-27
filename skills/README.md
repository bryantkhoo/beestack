# Working with Bee

Choose a task in a project you can run locally. Start with a question if you want to understand the behaviour before changing it.

| Claude Code | Codex |
| --- | --- |
| `/bee Why does a repeat request create two loans?` | `$bee Why does a repeat request create two loans?` |
| `/bee Fix duplicate loans and verify the stored result.` | `$bee Fix duplicate loans and verify the stored result.` |

For a local install, run the following from the project root in a POSIX shell. Set `BEESTACK` to the absolute path of this checkout. Keep machine-specific links out of version control.

```sh
install_bee_skills() (
  set -eu
  : "${BEESTACK:?Set BEESTACK to the absolute checkout path}"
  mkdir -p "$1"
  for skill in bee simplicity deep-modules domain-modelling prove-it-works; do
    test -f "$BEESTACK/skills/$skill/SKILL.md" || exit 1
    if test -e "$1/$skill" || test -L "$1/$skill"; then
      echo "Existing entry left untouched: $1/$skill" >&2
      continue
    fi
    ln -s "$BEESTACK/skills/$skill" "$1/$skill"
  done
)
```

Run `install_bee_skills .claude/skills` for Claude Code, `install_bee_skills .agents/skills` for Codex, or both. Check any existing entries for name collisions before use. You can also copy the five folders side by side. Start a fresh session.

[Bee](bee/SKILL.md) reads the relevant principles directly. It can use an existing project verifier or work with the project's own tools. Invoke Bee again in a new session.
