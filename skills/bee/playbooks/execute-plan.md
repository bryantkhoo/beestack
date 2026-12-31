# Execute an agreed plan

Use this loop for authorised implementation. A request to plan, inspect progress or review leaves the project unchanged. Keep the user's stopping point, budget and approval boundaries throughout. A plan grants no permission to publish or merge.

## Reconcile the objective

Start with the agreed outcomes, exclusions and acceptance checks. Reuse the project's plan. Follow the [backlog](backlog.md) on entry, handoff and every change of ownership or delivery. Keep one coordinator responsible for that record. Compare the actual branch tips, work in progress and evidence with the plan before selecting work.

Use [Slice](../../slice/SKILL.md) to fill gaps and detail only the next work. Check dependencies for unknown IDs and cycles. Resolve them from the source where possible. Otherwise hold the affected outcomes and their dependants, explain the missing decision and keep independent work moving. For a new system, establish the [walking skeleton](bootstrap.md) before releasing dependent features.

## Decide what can start

Check every prerequisite against the proposed starting revision. Normally the outcome is delivered and its verified effect is present there. For a stack, an unmerged parent can also qualify when all of the following hold.

- Stacking is within the granted scope and respects project rules. The proposed base contains all required changes together. Record the exact parent revisions in the existing plan or PR.
- The candidate passed integrated verification and independent review on those revisions. Confirm required CI checks passed and inspect unresolved findings. Hold the child for missing evidence, a correctness concern or a pending decision that could change its assumptions.
- The interface the child relies on is stable enough that starting now justifies potential rework. Prefer independent work when rebases would cascade through a fragile stack.

A verified parent stays in progress until it meets the backlog's delivery rule. Never close it to release a child. For multiple parents on separate branches, wait for a verified common base or establish one within scope and verify and review the combined result.

Follow [Change](change.md) for each code change. Confirm the task's verification capability and who can exercise it before dispatch. Establish missing capabilities within scope. Respect explicit human gates. Recheck the base and ownership when claiming the work.

## Choose the next work

Prefer work that removes a blocker on the path to the requested outcome. Consider time to completion, user priorities and the cost of delaying review or integration. Bound concurrent work by the user's limits, aggregate worker cost, host capacity, isolated workspaces, shared services and available reviewers. Reserve time to verify and checkpoint. Leave capacity idle if another assignment would create conflicts or overload integration.

Give each branch one writer. Keep coupled changes together. In [dedicated coordination](orchestrate.md), delegate even a single task and keep product edits with owners. Otherwise do one ready task directly when appropriate. Use [Swarm](../../swarm/SKILL.md) for independent assignments that benefit from parallel work. Outside dedicated coordination, use the same order sequentially if workers are unavailable.

Reconsider readiness when a result arrives, a prerequisite changes or a resource becomes available. Start newly eligible work without waiting for unrelated assignments where the host permits. On a host that returns results in batches, reassess after each batch.

For example, with two slots, start room synchronisation and chat. When synchronisation is verified and reviewed on a stable base, tile distribution can use the freed slot while chat continues. If both need the same exclusive test server, reserve separate times or serialise them.

## Check results and continue

Bee checks the returned diff against its assigned base, verifies the integrated candidate and follows [Review](../../review/SKILL.md) for each PR. Recheck the actual parent revisions before accepting a result. If a parent changes, pause affected descendants, preserve their work and invalidate stale evidence down the dependency chain. Reconcile the new base, inspect the resulting diffs, and repeat affected verification and review before relying on them. Continue unaffected work.

Checkpoint through the backlog and select again. If nothing is ready, distinguish running work from genuine blockers. Resolve prerequisites within scope or report the blocked outcomes, missing observations and next action. At a budget or authority boundary, preserve the handoff and identify unfinished work.

Before reporting completion, account for every requested outcome and verify the combined journey on the intended revision. Follow [Bee's delivery checks](../SKILL.md#check-delivery). If the request ends at review-ready PRs, report the stack, evidence and outstanding human decisions. Keep final landing open until confirmed.
