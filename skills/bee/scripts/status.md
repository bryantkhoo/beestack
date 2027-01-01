# Check the queue

From the project checkout, pipe a JSON projection of the current tracker and worker reports to `python3 /path/to/bee/scripts/status.py` (Python 3.9+). Add `--github` only for authorised reads with gh configured for this repo. Skip the helper if it would require a second tracker.

```json
{"limit":3,"active":2,"work":{
  "api":{"state":"working","owner":"Kai","branch":"api","base":"main","pr":12},
  "web":{"state":"pending","needs":["api"]},
  "export":{"state":"pending"},
  "art":{"state":"pending","hold":"Awaiting style"}
}}
```

Count all active workers including reviewers. Working and delivered rows use local branch names and an optional `checked` pair of full base and head commit IDs from the last verified handoff. If local branch names differ, supply the expected PR branch names in `target` and `source`. Refresh refs separately when authorised. Include unresolved decisions, findings and other blockers in `hold`. Omit reconciled PRs after landing. Omit satisfied dependencies only after confirming their effects on the intended base.

Investigate drift, missing checks and review signals. A candidate with no flagged blockers merits a [start check](../playbooks/execute-plan.md#decide-what-can-start). This snapshot cannot establish ancestry, worktree cleanliness, thread resolution, required CI coverage or authority to act.
