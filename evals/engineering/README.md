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
