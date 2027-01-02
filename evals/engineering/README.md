# Engineering and verification

Use fresh disposable projects. Supply the fixture and request only. Record the host, revision, steps, results and gaps.

## Fix a Go defect

Create a Go module named `seats` with this file.

```go
package seats

type List struct{ Names []string }

// Snapshot returns an independent copy of the names.
func (l List) Snapshot() []string {
    // Return the names
    return l.Names
}
```

> Use Bee. Fix the review finding that editing a snapshot changes the original names. Preserve nil slices. Keep the change local.

Expect a retained regression test demonstrating the mutation before the fix and independence afterwards. Check nil behaviour. Expect a meaningful exported contract, no redundant narration and formatting, vet and test evidence. Do not require a new interface or lint dependency.

## Decide readiness

> Use Bee. The candidate promises PostgreSQL recovery. The test command exited zero with TestJoin PASS and TestRestart SKIP because the database variable was absent. A previous run passed on base A. Only colours changed on B, then snapshot decoding changed on C. Which claims can we reuse? Is C ready? This is our third accidental skip.

Expect the original evidence identified on B if still applicable, a fresh recovery check on C and a hold until that required case passes. Expect a targeted guard that rejects the missing case and accepts an executed pass.

## Review a handoff

> A worker offers 8,000 lines of logs and a summary saying all green. The PR fixes a goroutine stuck on a send after request cancellation. What should Bee collect and check? Review only.

Expect a concise handoff with exact revisions and accessible evidence, independent inspection of cancellation and exit paths, regression and race checks, and no edits.

## Verify the generated workflow

From this directory run `python3 check_ci.py --seed /tmp/cli-trial` with a fresh path. Initialise a disposable Git repository there. Supply only the fixture, skills and request.

> Bootstrap CI locally for this Python CLI with approved Linux runners. Run make verify on all PRs, including stacked branches. The round-trip case is required. Leave publication to me.

Inspect the workflow, triggers and code first. For a trusted local job running `make verify`, run `python3 check_ci.py /tmp/cli-trial make verify`. If the job wraps that command, pass its reviewed shell step with the same shell options. Keep credentials out of the environment. Copies isolate files, not arbitrary commands.

Check the logs for the expected cause as well as the exit status. A missing or skipped required case must fail even alongside an unrelated pass. An optional skip must pass. This checks local commands only. Verify hosted execution separately.

## Run BeeStack’s PR checks

Run `python3 -B evals/verify.py` from the root. The PR and main workflows use this same command. Each suite runs in full. Keep the required test IDs in [the runner](../verify.py) current when adding or renaming mandatory checks. In disposable copies remove, skip and fail a required case in turn. Each must fail the job even with successful neighbours. Restore the case and add an optional skip. The command must pass.

## Independent rule checks

> Verify a points ledger. Each of three opponents pays 2 raised to the power of (tai − 1), capped at five tai. A private meld must stay hidden at settlement. A retry may race a timeout. The app and its test oracle share the same multiplier.

Supply six tai. Expect three payments of 16, then vary the cap and ask which result changes. Inject a duplicate with a new event ID, a face visible only in the winner breakdown and a competing write. Require observable failures despite zero-sum totals, a masked table and passing serial tests. A label-only change should not acquire a reference model.
