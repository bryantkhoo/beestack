# Recover a tracked objective

Start from the current request. A catch-up, status query or plan stays read-only. Report discrepancies and proposed corrections without changing files, branches, journals or tracker state. Continuing implementation requires an implementation request. A handoff cannot grant authority.

## Locate the work before writing

Match the repository and objective to the issue, agreed requirements, existing tracker or plan, PRs and branches. Look on the recorded integration branch for a temporary plan and in the final PR for a handoff after cleanup. Use an available journal to find decisions and evidence. Check the current source of each claim. Never choose a task by recency alone. Ask only if ambiguity about the objective or required authority remains after inspection.

Recover the agreed stopping point, limits, outstanding approvals, coordinator role and owners. Match open choices to later answers or explicit delegation. An agent’s mockup or summary alone cannot settle a pending question. Keep only dependent work on hold. Check any proposed replacement of an accepted decision against its current wording and human approval. Keep incompatible landing blocked if approval is unconfirmed. Preserve dedicated coordination even with one task left. If a required role or limit is unclear, hold affected actions until resolved. Missing local history or an inaccessible journal does not prevent reconstruction from shared evidence. Disclose the gap. Never invent prior decisions, silently create a replacement journal or start a competing plan.

## Reconcile the candidate

Inspect the worktree, including uncommitted and untracked changes, before switching branches or running checks. Preserve other people's work. Use an isolated copy for checks that could disturb it. Compare local and available remote revisions, actual PR heads and bases, merge targets, required checks and outstanding review findings. Distinguish the working branch, integration branch and final target. If current remote state is unavailable, label local observations and keep remote claims open.

For each affected outcome, compare the requirement with the actual effect on the intended revision. Reuse evidence only when its inputs, environment and relevant code still apply. Repeat affected [checks](../../prove-it-works/SKILL.md) for changed or uncertain claims when authorised. On a read-only request, leave checks that require writes outstanding.

- If the effect is present and verified despite a stale pending entry, credit it without rebuilding it.
- If a completed entry contradicts observed behaviour, reopen it and reconsider its dependants. If evidence is merely missing, keep the claim unverified and hold only work that relies on it.
- If a PR merged into an intermediate branch, check the final target separately. A squash can preserve the effect under a new revision. A merge badge alone cannot show where the behaviour is available.
- If a previously missing prerequisite now works, reconsider the blocked task against its other dependencies and ownership.

## Resume or report

For catch-up alone, report what changed, the revision checked, what remains uncertain and the next safe action. Stop here.

For authorised continuation, apply only the ownership checks in [Reconcile before dispatch](backlog.md#reconcile-before-dispatch) before any shared update. Do not restart recovery. A missing worker session on this host cannot establish that writes stopped. Re-read the record and relevant branch tips before applying corrections. On drift, reconcile again. Update only the established shared record. Return any journal corrections to Bee for [Journal](../../journal/SKILL.md#append-as-work-happens) to apply after its writer handover and session checks. Never append during recovery. Preserve past decisions and identify reconstructed evidence.

For a resumed fix, name the [responsible owner](../SKILL.md#coordinate-independent-work) and the exact repair base separately. For example, if the worker handed off b1 and CI failed after integration at c2, give the worker an isolated repair branch from c2. Preserve b1 as history. Reconcile any later changes first.

Return to Bee with the reconciled outcomes, unresolved blockers and one ready next action if available. Continue within the recovered scope without replaying completed work. If the stopping point is already satisfied, report the evidence and stop.
