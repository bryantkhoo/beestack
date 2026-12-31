# Execute an agreed plan

Use this loop for authorised implementation. A request to plan, inspect progress or review leaves the project unchanged. Keep the user's stopping point, budget and approval boundaries throughout. A plan grants no permission to publish or merge.

## Reconcile the objective

Start with the agreed outcomes, exclusions and acceptance checks. Reuse the project's plan. Follow the [backlog](backlog.md) on entry, handoff and every change of ownership or delivery. Keep one coordinator responsible for that record. Compare the actual branch tips, work in progress and evidence with the plan before selecting work.

Use [Slice](../../slice/SKILL.md) to check the split against the agreed outcomes, including when the existing plan proposes one PR. Respect agreed delivery limits and preserve work in flight. Detail only the next work. Before dispatch, record each selected outcome’s requirement, acceptance example, owner, base, branch and intended PR or local handoff in the existing record. Explain any grouping. When interfaces settle, [recheck the split](../../slice/SKILL.md#recheck-grouped-changes). If it changes, coordinate with owners before moving work. Preserve edits, update dependencies and bases, and apply the same start and review gates to the new candidates. Never rewrite published history without authority.

Check dependencies for unknown IDs and cycles. Resolve them from the source where possible. Otherwise hold the affected outcomes and their dependants, explain the missing decision and keep independent work moving.

For a new system, establish the [walking skeleton](bootstrap.md) before releasing dependent features. Limit bootstrap to the first demonstrable path. Reassess the remaining work and coordinator role immediately after it passes.

## Decide what can start

Check every prerequisite against the proposed starting revision. Normally the outcome is delivered and its verified effect is present there. For a stack, an unmerged parent can also qualify when all of the following hold.

- Stacking is within the granted scope and respects project rules. The proposed base contains all required changes together. Record the exact parent revisions in the existing plan or PR.
- The candidate passed integrated verification and independent review on those revisions. Confirm required CI checks passed and inspect unresolved findings. Hold the child for missing prerequisite evidence, a correctness concern or a pending decision that could change its assumptions. A later acceptance check blocks the child only if it controls that dependency.
- The interface the child relies on is stable enough that starting now justifies potential rework. Prefer independent work when rebases would cascade through a fragile stack.

A verified parent stays in progress until it meets the backlog's delivery rule. Never close it to release a child. For multiple parents on separate branches, wait for a verified common base or establish one within scope and verify and review the combined result.

Follow [Change](change.md) for each code change. Confirm the start checks and who can exercise them before dispatch. Establish missing start capabilities within scope. Respect explicit human gates. Recheck the base and ownership when claiming the work.

## Choose the next work

Prefer work that removes a blocker on the path to the requested outcome. Consider time to completion, user priorities and the cost of delaying review or integration. Bound concurrent work by the user's limits, aggregate worker cost, host capacity, isolated workspaces, shared services and available reviewers. Reserve time to verify and checkpoint. Leave capacity idle if another assignment would create conflicts or overload integration.

Give each branch one writer. Keep coupled changes together. In [dedicated coordination](orchestrate.md), delegate even a single task and keep product edits with owners. Otherwise do one ready task directly when appropriate. Use [Swarm](../../swarm/SKILL.md) for independent assignments that benefit from parallel work. Outside dedicated coordination, use the same order sequentially if workers are unavailable.

Reconsider readiness when a result arrives, a prerequisite changes or a resource becomes available. Start newly eligible work without waiting for unrelated assignments where the host permits. On a host that returns results in batches, reassess after each batch.

For example, with two slots, start room synchronisation and chat. When synchronisation is verified and reviewed on a stable base, tile distribution can use the freed slot while chat continues. If both need the same exclusive test server, reserve separate times or serialise them.

## Check results and continue

Bee checks the returned diff against its assigned base and [rechecks grouped changes](../../slice/SKILL.md#recheck-grouped-changes) before review. Verify the integrated candidate and follow [Review](../../review/SKILL.md) for each PR. Recheck the actual parent revisions and current writer before accepting a result. Hold stale or duplicate handoffs for reconciliation. If a parent changes, pause affected descendants, preserve their work and invalidate stale evidence down the dependency chain. Reconcile the new base, inspect the resulting diffs, and repeat affected verification and review before relying on them. Continue unaffected work.

Apply [Delivery](delivery.md) to each authorised PR as it becomes eligible. A required check that runs only on a PR can justify opening a draft. Keep dependent work gated until the prerequisite passes. Record current evidence before selecting the next outcome. A pending check on one PR should not monopolise the coordinator while independent work is ready.

## Decide whether to continue

- Check the scope of every pause, stopping point and limit first. A project-wide stop overrides all continuation rules. Stop dispatch and integration, ask active owners to pause, preserve their candidates and report any unconfirmed writes. For a local limit, pause only the affected work. Never treat silence as a handoff.
- Before another repair or review, match the finding to the current base and candidate. Reuse a settled result for the same evidence. If the same failure persists, identify a different cause or a check that can distinguish the remaining explanations. Without a useful next observation, leave that outcome blocked. Never count retries as verification.
- Within the remaining scope, return to scheduling after each PR handoff. Continue independent work. If only an active worker or check can advance the task, wait within the agreed supervision limits. If only a human decision, physical test or unavailable service remains, hand off the exact missing observation and stop unless asked to monitor. Preserve the last attempt, outstanding requirements, owner and resume condition in the existing record. Resume from that evidence when the condition changes.

Before reporting completion, account for every requested outcome and verify the combined journey on the intended revision. Follow [Bee's delivery checks](../SKILL.md#check-delivery). For review-ready PRs, verify the combined candidate on a common base in isolation when authorised. Report the stack, evidence and outstanding human decisions. If required combined checks remain open, say so and withhold milestone readiness. Keep final landing open until confirmed.
