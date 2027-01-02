# Execute an agreed plan

Use this loop for authorised implementation. A request to plan, inspect progress or review leaves the project unchanged. Keep the user's stopping point, budget and approval boundaries throughout. A plan grants no permission to publish or merge.

## Reconcile the objective

For authorised hosted PRs, [check access](delivery.md#establish-the-stopping-point) on entry. Even for an existing product, check the first PR can run its required jobs. If coverage is missing, apply the [CI setup rules](bootstrap.md#prove-it-can-be-repeated) to the existing verification command.

Start with the agreed outcomes, exclusions and acceptance checks. Reuse the project's plan. Follow the [backlog](backlog.md) on entry, handoff and every change of ownership or delivery. Keep one coordinator responsible for that record. Compare the actual branch tips, work in progress and evidence with the plan before selecting work.

Use [Slice](../../slice/SKILL.md) to check the split against the agreed outcomes, including when the existing plan proposes one PR. Respect agreed delivery limits and preserve work in flight. For a milestone, scan the whole scope on entry and whenever interfaces settle. Separate work that can be exercised against a stable fixture from wiring that needs a live dependency. Detail only the next assignments. Before dispatch, record each selected outcome’s requirement, acceptance example, owner, base, branch and intended PR or local handoff in the existing record. Explain any grouping. When interfaces settle, [recheck the split](../../slice/SKILL.md#recheck-grouped-changes). If it changes, coordinate with owners before moving work. Preserve edits, update dependencies and bases, and apply the same start and review gates to the new candidates. Never rewrite published history without authority.

Check dependencies for unknown IDs and cycles. Resolve them from the source where possible. Otherwise hold the affected outcomes and their dependants, explain the missing decision and keep independent work moving.

For a new system, establish the [walking skeleton](bootstrap.md) before releasing dependent features. Parallelise independently testable parts of that path. Reassess coordination as soon as contracts and checks are ready and dependencies when the journey passes.

## Protect the first usable milestone

Identify the earliest agreed outcome a user can complete and the shortest chain of prerequisites to demonstrate it. At each plan change, ask what would fail without each dependency. Remove incidental dependencies from the plan and proposed bases. For example, a playable hand needs legal bot moves, while richer personalities can ship separately.

Give that chain priority when assigning owners, shared files, checks and integration time. Use spare capacity for authorised enhancements that can proceed independently. Keep them off the critical path. Respect explicit scope and acceptance gates. At each milestone report what users can now do on which revision, the evidence, the next missing step and any decision needed.

## Decide what can start

Check every prerequisite against the proposed starting revision. Normally the outcome is delivered and its verified effect is present there. For a stack, an unmerged parent can also qualify when all of the following hold.

- Stacking is within the granted scope and respects project rules. The proposed base contains all required changes together. Record the exact parent revisions in the existing plan or PR.
- The candidate passed integrated verification and independent review on those revisions, even for a mechanical parent. Confirm required CI checks passed and inspect unresolved findings. Hold the child for missing prerequisite evidence, a correctness concern or a pending decision that could change its assumptions. A later acceptance check blocks the child only if it controls that dependency.
- The interface the child relies on is stable enough that starting now justifies potential rework. Prefer independent work when rebases would cascade through a fragile stack.

A verified parent stays in progress until it meets the backlog's delivery rule. Never close it to release a child. For multiple parents on separate branches, wait for a verified common base or establish one within scope and verify and review the combined result.

Follow [Change](change.md) for each code change. Confirm the start checks and who can exercise them before dispatch. Establish missing start capabilities within scope. Respect explicit human gates. Recheck the base and ownership when claiming the work.

## Choose the next work

Consider time to completion, user priorities and the cost of delaying review or integration. Bound concurrent work by the user's limits, aggregate worker cost, host capacity, isolated workspaces, shared services and available reviewers. Reserve time to verify and checkpoint. Leave capacity idle if another assignment would create conflicts or overload integration.

Give each branch one writer. Keep coupled changes together. In [dedicated coordination](orchestrate.md), delegate even a single task and keep product edits with owners. Otherwise do one ready task directly when appropriate. Use [Swarm](../../swarm/SKILL.md) for independent assignments that benefit from parallel work. Outside dedicated coordination, use the same order sequentially if workers are unavailable.

For a milestone, keep a ready queue in the existing plan or tracker. Show active assignments, ready work in priority order and what would unblock the rest. Include verification, review and integration alongside implementation. Count every active worker, including reviewers, against the same applicable limits.

On entry, after each handoff and whenever a prerequisite or resource changes, check stop conditions and reconcile active owners first. Queue returned candidates for their next check. Refill available slots before waiting or starting a lengthy check. On batch hosts, do this after each batch. If work remains and capacity goes unused, record the constraint and when to reconsider it. Never invent work to fill a slot.

At the first usable UI journey, have a fresh reviewer try the primary task unaided, including a difficult choice and its consequence. Reuse a scheduled reviewer when independent. Show the owner the actual flow and any unresolved design tradeoff while changes are still cheap. Continue independent work and keep the [human merge gate](../SKILL.md#check-delivery).

During repairs, identify which prior results the delta invalidates. Share the failing case, affected consumers and revision with the owner. Reuse one in-flight check for the same revision, inputs and scope where independence permits. Run focused checks during iteration and all [required checks](../../prove-it-works/SKILL.md#reuse-evidence) at their gates.

Queue each planned PR for review as soon as its integrated checks pass. If capacity is full, reserve the next available slot. Reserve capacity for checks that release dependent work. Use [Review](../../review/SKILL.md) to size coverage. If two reviewers are needed and only one fits, sequence them. While reviewers examine one verified candidate, Bee can verify another. Integrate each eligible result on the authorised integration branch as it clears its gates. Respect human merge decisions.

For example, with three slots, two workers can review a returned room change while a third builds the sound engine against recorded events. Live audio wiring still waits for the verified room interface.

## Check results and continue

Bee checks the returned diff against its assigned base and [rechecks grouped changes](../../slice/SKILL.md#recheck-grouped-changes) before review. Verify the integrated candidate and follow [Review](../../review/SKILL.md) for each PR. Recheck the actual parent revisions and current writer before accepting a result. Hold stale or duplicate handoffs for reconciliation. If a parent changes, pause affected descendants, preserve their work and invalidate stale evidence down the dependency chain. Reconcile the new base, inspect the resulting diffs, and repeat affected verification and review before relying on them. Continue unaffected work.

Apply [Delivery](delivery.md) to each authorised PR as it becomes eligible. If CI needs a PR, open an authorised draft as soon as the change is safe to publish. Track the run alongside active assignments. Route failures to the owner and reschedule when results arrive. Keep dependent work gated until the prerequisite passes. Record current evidence before selecting the next outcome. A pending check on one PR should not monopolise the coordinator while independent work is ready.

## Decide whether to continue

- Check the scope of every pause, stopping point and limit first. A project-wide stop overrides all continuation rules. Stop dispatch and integration, ask active owners to pause, preserve their candidates and report any unconfirmed writes. For a local limit, pause only the affected work. Never treat silence as a handoff.
- Before another repair or review, match the finding to the current base and candidate. Reuse a settled result for the same evidence. If the same failure persists, identify a different cause or a check that can distinguish the remaining explanations. Without a useful next observation, leave that outcome blocked. Never count retries as verification.
- Within the remaining scope, return to scheduling after each PR handoff. Continue independent work. If only an active worker or check can advance the task, wait within the agreed supervision limits. If only a human decision, physical test or unavailable service remains, hand off the exact missing observation and stop unless asked to monitor. Preserve the last attempt, outstanding requirements, owner and resume condition in the existing record. Resume from that evidence when the condition changes.

Before milestone completion, account for every requested outcome, verify the combined journey and obtain an independent audit of integration gaps on that revision. For a runnable product, have the independent auditor derive a realistic journey from the brief before consulting existing tests. Exercise the integrated product through its intended interface. Combine states that could interfere, such as reconnecting during a timed decision. For UI work compare [actual renders](../../prove-it-works/SKILL.md#check-visual-requirements) with the agreed direction. For authorised repairs, return defects to their owners and have the auditor verify the new candidate. Record unobserved requirements separately.

Reuse applicable review evidence. Follow [Bee's delivery checks](../SKILL.md#check-delivery). For review-ready PRs, verify the combined candidate on a common base in isolation when authorised. Report the stack, evidence and outstanding human decisions. If required combined checks remain open, say so and withhold milestone readiness. Keep final landing open until confirmed.
