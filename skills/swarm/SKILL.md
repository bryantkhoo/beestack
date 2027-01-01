---
name: swarm
description: Coordinate independent workers for a shared goal. Use on request or when Bee can safely run separate tasks in parallel.
disable-model-invocation: true
---

# Swarm

Coordinate one round of work and return a consolidated result. Preserve the caller's scope and permissions. A question or investigation leaves the project unchanged. If the user wants competing solutions judged, use [Pollinate](../pollinate/SKILL.md) instead. Leave code review to [Review](../review/SKILL.md).

## Decide what can run together

Name the outcome and the evidence it needs. Identify prerequisites, independent outputs, shared writes and the final combined check. Finish blocking work first. Keep one owner for coupled changes until the shared decision is settled. Different files can still depend on an unsettled interface.

Choose the smallest useful split within the caller's budget and host limits. If only one task is ready, do it directly. Keep this decision internal unless it changes cost, timing or scope materially. If already journalling, record the split and why.

## Isolate the work

Read-only workers may share a stable snapshot. For edits, reuse each owner’s isolated worktree or create a separate copy of the intended starting state, including relevant uncommitted inputs. Check the revision and local changes before dispatch. Assign disjoint write scopes for changes that will be combined. Keep alternative attempts separate and return them unranked.

Check what each worker's commands will write, including generated files, ports, databases and evidence. Give each its own resources or run conflicting operations in sequence. Two worktrees can still reset the same database. Reserve shared integration files, the backlog and the journal for one writer.

## Dispatch and collect

For behaviour changes, identify [when each check is due](../prove-it-works/SKILL.md#decide-when-evidence-is-due). For start checks, confirm the runner and environment. Include the command or steps, required inputs and expected observation in the brief. Arrange any coordinator-only start check before dispatch. Hold work with no viable start check. Carry later evidence, missing devices and unassigned testers into the handoff and hold the corresponding gate.

Launch ready tasks concurrently using the host's worker support. Start each brief with the resolved path to [worker.md](../bee/worker.md) and instruct the worker to read it first. Supply its contents if the path is inaccessible. Give each worker the goal, relevant project guidance, exact input, allowed changes and output location. Specify the observation that would expose a mistake in each task. For an export, compare IDs and counts with the input. Reopening a report only proves the report exists. Require the result, evidence and gaps. For edits, pass the exact candidate identity and confirmation of paused writes through to the coordinator. Treat a missing handoff as unresolved. Workers must not delegate, publish or integrate each other's changes.

Track each assignment to completion or an explicit gap. If delegation is unavailable, do safe work sequentially and disclose the fallback. Never simulate independence. If a worker stalls or loses contact, establish that it stopped or isolate its replacement before reassigning work. Accept at most one output for that assignment. Continue unrelated tasks.

## Check and hand back

Inspect the outputs against the starting state, allowed scope and requested outcome. Use [Prove it works](../prove-it-works/SKILL.md). A stale build, unsupported claim or missing report leaves that part unverified. Preserve conflicting evidence and investigate it. Recheck or complete missing work where possible. A partial result cannot establish the whole goal.

When Bee called, return each checked result as it becomes available if the host supports it. Hand back scoped outputs and outstanding gaps for Bee to integrate and verify. Preserve the owner of each contribution for [follow-up fixes](../bee/SKILL.md#coordinate-independent-work), even when branches are combined. On direct invocation, integrate only requested, authorised changes and check the combined result yourself. If edits overlap unexpectedly, keep both versions and reconcile before applying. Never overwrite unrelated work.

Use [Prose](../prose/SKILL.md) to report the outcome, evidence and remaining gaps once. Preserve outputs and evidence beyond cleanup. Remove only temporary resources you created after workers stop and the handoff is secure. Flag any resources that still need attention.
