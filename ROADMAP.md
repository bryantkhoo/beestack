# BeeStack roadmap

## 1. Prove one agent can tell whether a change works

Start with the [reconnect contract](ARCHITECTURE.md#a-narrow-path-through-one-change). Build a small disposable product fixture and a verification procedure. Give a fresh agent the outcome and the checkout. Keep the expected verdicts outside the worker’s instructions.

| Candidate or condition | Expected verdict | What it tests |
| --- | --- | --- |
| Returns both hands, hides the opponent’s tiles in the UI | Fail | The agent observes the actual message |
| Returns no hands | Fail | The check requires the promised behaviour too |
| Returns the correct hand and public count | Pass | The ordinary path works |
| Equivalent result using a different internal representation | Pass | The check tolerates a refactor |
| Second client missing | Inconclusive | Missing evidence stays visible |
| Old build running | Inconclusive until the right build runs | The result belongs to the candidate |

Run the same cases with ordinary project instructions alone and then with the proposed skill. Keep the starting revision, tools and permissions equal. Record false passes, false blocks, interruptions, time and cost per accepted result. Inspect what ran. A correct guess about a fixture proves little.

**Exit.** The fresh agent reproduces the relevant failure, accepts both working implementations and holds the incomplete cases. Someone else can rerun its evidence from a clean start. If a project command alone settles a check, keep it there.

## 2. Test where guidance belongs

Try the procedure in two hosts. Inspect registration, direct selection, natural requests, a near miss and a delegated run. Remove one reference at a time. Look for the smallest change that restores the lost behaviour. Check that a question about a feature never starts implementation by itself.

Try communication guidance separately. Pair a challenge containing only pressure with one containing new evidence. Try a brief status report and an explanation of a difficult mechanism. Compare answers blind. Track unnecessary interruptions and whether the reader understands what remains uncertain.

**Exit.** We know which instructions reach each actor and can distinguish a loading failure from a judgement failure. Personal preferences can change without altering a product’s engineering policy.

## 3. Bootstrap a real project

Identify what its owner wants to create personally, its constraints and one outcome worth demonstrating. Discover existing commands before adding new ones. Establish an end-to-end path, exercise its failure case and preserve a known-good example.

**Exit.** A new session can drive and reset that path. The product can run its own checks without the toolkit.

## 4. Put a small change through the whole path

Explore alternatives, resolve consequential decisions, then approve the smallest independently useful outcome. Preserve the contract outside the chat. Let a worker implement it. Compare an independent check of behaviour with a review of engineering quality.

**Exit.** The owner can tell what changed, which failure the checks would catch and what still needs judgement. A change to a protected baseline cannot certify itself.

## 5. Switch hosts and versions

Hand an unfinished change to the other host. Reverse roles. Move the branch, expire a grant and remove a fixture. Upgrade one test consumer, leave another pinned, then restore the old revision. Rehearse personal instruction sync in temporary profiles. Preview, repeat and remove it without altering unrelated settings.

**Exit.** Neither successor trusts a stale result. Both recover the next safe action. An upgrade is reviewable and reversible.

## 6. Delegate delivery, then parallelise

Exercise publication, merge and deployment separately in an isolated environment. Include a merge that triggers deployment. Rehearse a failed health check and recovery. Authorise only actions with reliable evidence and understood consequences.

Then compare a single worker against parallel workers on independent changes. Introduce a shared write to check whether the lead recognises the dependency. Measure rework and owner attention alongside elapsed time.

**Exit.** A qualified change can proceed without a redundant question. A risky or unverified action stops. Additional workers earn their cost on comparable outcomes.

## 7. Learn from repeated failures

Replay a real failure. Try a narrower interface, a type or an executable check before adding another instruction. Keep a scoped example where judgement matters. Promote a local lesson only when it also helps elsewhere.

Add persistent coordination when work repeatedly stalls waiting for a new run. Build an installer or diagnostic command only when existing mechanisms leave a reproducible gap.

[Architecture](ARCHITECTURE.md) · [Philosophy](PHILOSOPHY.md)
