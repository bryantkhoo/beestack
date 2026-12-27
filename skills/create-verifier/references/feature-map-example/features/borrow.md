# Borrow a title twice

Start with the empty collection from [setup](../verifier.md). The borrowing rule in the project README requires a duplicate to exit 2 and leave the collection unchanged.

```sh
shelf borrow "Dune" > "$proof/first"
shelf list > "$proof/before"
status=0
shelf borrow "Dune" > "$proof/retry" 2>&1 || status=$?
printf '%s\n' "$status" > "$proof/status"
shelf list > "$proof/after"
cat "$proof/before" "$proof/status" "$proof/after"
```

Both lists must contain exactly one title, `Dune`. The second borrow must exit 2. A second copy, a missing loan or a successful retry violates the rule. If an unrelated environment error prevents observation, report the gap. Keep the transcript and finish cleanup as described in setup.
