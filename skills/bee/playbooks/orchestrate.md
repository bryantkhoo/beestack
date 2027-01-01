# Coordinate a sustained project

Use [Execute plan](execute-plan.md) for dependencies, scheduling, budgets and delivery. This playbook changes who implements and how Bee supervises the work. It grants no extra permissions.

## Decide when to switch

Assess the agreed scope before deciding how to package it. When the user entrusts Bee with a milestone across sessions and at least two outcomes can be implemented and checked by separate owners, switch to dedicated coordination as soon as the prerequisites below hold. Apply the same rule when sustained supervision of multiple owners is otherwise required. An estimate that everything will fit today or a plan for one PR cannot waive the switch.

Outside that scope, keep single-owner changes and short parallel assignments in the usual workflow. Respect limits on delegation and publication. A request for one PR constrains delivery, even when several owners contribute.

If already coordinating this objective, retain that role on resume. For a new switch, confirm the team can assign isolated work, recover its state and exercise a real end-to-end path. Reuse current evidence. For a new project Bee may build and verify the [walking skeleton](bootstrap.md) directly first. Research and verification setup can proceed earlier.

If workers are unavailable or forbidden before the switch, explain the limit and proceed sequentially where authorised. Record any unmet prerequisite and reassess after bootstrap, at milestones and when capabilities change. Never claim independent coverage from a single agent.

Once ready, record the switch and why in the shared plan or tracker used by the [backlog](backlog.md). A local journal alone cannot carry the role across hosts. If the shared record is unavailable, resolve that prerequisite before switching. Include the objective, agreed stopping point, limits and verified starting revision. Tell the user without introducing another approval gate. On resume, recover the role and reconcile the record with current branches, active workers and evidence before assigning work.

## Assign implementation to owners

For the rest of this objective, Bee coordinates even when only one task is ready. This overrides direct implementation and sequential fallbacks in Bee, Execute plan and Swarm. Bee never authors product edits, tests, fixes or conflict resolutions in this role. If worker access disappears, checkpoint, continue available coordination and report the blocked work.

Keep the [specifications](../SKILL.md#preserve-technical-contracts) coherent across PRs. Assign shared index and architecture edits to one writer at a time in landing order. Delegate any corrections. Independent capability work can proceed in parallel.

Use [Bee's worker instructions](../worker.md) for every owner. Dispatch a single owner directly or use [Swarm](../../swarm/SKILL.md) for independent assignments. Record the owner, branch, starting revision and current candidate in the existing tracker or plan. Require a candidate identifier and confirmation of paused writes in every implementation handoff. Provide the task brief, verified inputs, allowed files, acceptance checks, evidence to return and relevant decisions. Confirm the task-specific check before dispatch. Workers cannot expand scope, delegate or publish.

Follow [Bee’s ownership rules](../SKILL.md#coordinate-independent-work) for each outcome, including work first implemented by Bee during bootstrap. At the switch, name an owner for follow-up on that work.

Bee independently checks the actual candidate, arranges review and controls integration and authorised publication. Before moving a shared ref, confirm the owner has handed off the exact candidate, stopped writing and the expected base still matches. Integrate verified work without editing it. Return any necessary edits to an owner. Record the handoff before resuming writes. Only Bee updates shared progress.

Keep the coordinator’s context focused on decisions. Reuse current project guidance and verified setup across briefs. Pass relevant excerpts and stable links accessible to each owner. Ask for concise outcomes, candidate identity, checks, gaps and decisions needed. Keep bulky logs in authorised artifacts. Inspect the source evidence for disputed claims, failures and independent verification.

## Recover from stalls

Use [the continuation rules](execute-plan.md#decide-whether-to-continue) for stalled work. Where a new observation is possible, repair the verification environment through an owner, request independent diagnosis or reconsider the split. Never weaken acceptance to unblock a task.

- For a confirmed departure, recover the last verified revision and inspect outstanding edits. Transfer ownership explicitly. Give the replacement the original brief, current revisions, evidence, failed attempts, unresolved findings and next check. Reproduce the relevant state before continuing.
- For uncertain ownership, follow the [backlog recovery rules](backlog.md#reconcile-before-dispatch). Silence is insufficient. If isolated recovery is authorised, keep both paths distinct. Compare any late result against the current base and accept at most one reconciled candidate. Preserve the other work until safe cleanup is confirmed.

Keep independent work moving. At a stop or handoff, record active owners, last confirmed revisions, open checks and who can resume. State whether any workers are still running. Finish only at the agreed delivery boundary with evidence for the combined outcome.
