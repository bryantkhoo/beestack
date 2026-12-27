# Restore a player's seat after a disconnect

Issue #42 · Branch `reconnect`

## Run 1 · 2026-05-04 · Start with the reconnect rule

Status: active

### D1 · 10:05 UTC · Keep the turn clock running

Pausing would let a player stall a ranked game. The disconnect rule in issue #42 reserves the seat for 60 seconds while the turn continues.

### D2 · 10:36 UTC · Check the reconnect deadline

Build `a1` met the 200 ms p95 target at 151 ms. See the latency report in CI run 318.

Checked D1 against the issue and D2 against CI. Independent review was unavailable. The fix for overlapping connections still needs testing.

Status: paused

## Run 2 · 2026-05-05 · Resume with two connections

Status: active

### D3 · 09:14 UTC · Reject moves from the old connection

Closing the old socket left time for one last discard. After adding a session version check on the server, none of the 100 paired retries on `b2` produced a second discard. See the overlap test in CI run 321.

### D4 · 09:22 UTC · Recheck latency after D3

The latency report in CI run 321 gives a median of 97 ms. D2 covers the earlier build. The current p95 is unknown.

An independent reviewer checked D3 and D4 against CI and flagged the missing measurement in D4. Measure p95 on `b2` before claiming the target is met.

Status: paused
