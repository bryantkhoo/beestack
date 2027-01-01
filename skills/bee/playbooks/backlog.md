# Keep track of an objective

Bee coordinates the work. [Slice](../../slice/SKILL.md) proposes outcomes and dependencies. Only the coordinator changes the backlog. Workers return evidence and proposed corrections. A request to inspect, plan or catch up leaves files, branches and issues unchanged.

## Keep one record

Find the project's tracker or existing plan for this objective. Follow its conventions, including how it closes work. A Git remote alone doesn't establish a tracker. If the tracker is unavailable or you lack permission to update it, report the gap and proposed changes. Never start a competing record.

If the project has no established tracker or plan, keep one temporary `PLAN.md` on the working integration branch. Identify the branch that collects the work and the final delivery target separately. Respect branch protections. Keep the temporary plan off the final branch when the two differ. For a sole target such as main, keep the plan on a working branch until the final PR and carry a durable handoff through landing. If the path already serves another purpose, leave it intact and agree on a safe location.

Example during a library rollout:

    Source: SPEC.md
    Integration: integration/loans
    Final target: main

    | ID | Outcome | Depends on | Status | Source | Working branch |
    | --- | --- | --- | --- | --- | --- |
    | 01 | Filter overdue loans via API | — | Delivered | SPEC.md#filter | — |
    | 02 | Filter the loan list | 01 | In progress | SPEC.md#list | feat/list |
    | 03 | Export overdue flags | — | Pending | SPEC.md#csv | — |

Keep IDs stable. Link to the current requirement. Add a worker reference when available and a short note for blockers the dependencies cannot express. Keep detailed checks in the execution brief and decisions in the journal. Map the following meanings onto existing tracker states without imposing new labels.

- **Pending** means unclaimed. Start only when each prerequisite is satisfied on the intended base under [Execute plan](execute-plan.md#decide-what-can-start) and other blockers are clear.
- **In progress** means claimed or awaiting integration or verification. Record the working branch before dispatch. A green worker branch is still in progress.
- **Delivered** means the outcome is present and verified on the named integration branch. End the active writing assignment. Retain the implementation owner, paused write status, handed-off revision and integrated revision for follow-up through review and landing. Respect tracker closure rules and outstanding human gates. This does not establish final delivery on another branch.

## Reconcile before dispatch

On entry, compare requirements, ownership and actual revisions before selecting work. For an existing objective, use [Recover](recover.md) to reconcile outcomes. Reuse a current reconciliation from Bee. Apply the ownership checks below before writing or dispatching.

- Check active ownership with the host when available. Age, silence and an absent local branch cannot prove abandonment. Leave active work to its owner. For a confirmed handoff, recover the latest useful changes and verify them before continuing.
- If ownership is uncertain, preserve the original branch and worker reference. Continue independent work. If recovery is necessary and authorised, use a separate branch and isolated workspace from the last confirmed revision. Record both paths. Check for late work and reconcile before accepting a single result. Never write to the original branch or share mutable resources with a possibly live worker.

Choose a ready outcome within the request. Re-read the shared record before claiming or updating it. If another coordinator may be active, establish one writer before dispatch. Stop contested updates on drift and reconcile. A status field alone cannot provide mutual exclusion.

## Advance and checkpoint

Have Slice expand only the ready work being taken up. On entry and resume, check each selected PR against a written requirement. Reuse a precise issue or specification section. Fill gaps in the existing record with the scope, exclusions and acceptance example. Create an issue only when authorised and consistent with the chosen tracker. Keep proposed updates local when publication is unavailable.

Give each worker the [shared verification commands](bootstrap.md#prove-it-can-be-repeated) and scope to extend them for new behaviour. Coordinate edits to shared checks. Give each worker a self-contained brief with the requirement, relevant context and revision, ownership boundaries, expected behaviour, checks and evidence to return. Review and verify the integrated result before marking delivery.

Update the backlog on ownership, dependency or delivery changes. Before pausing or changing hosts, leave a concise handoff in the existing shared record. Include the objective and stopping point, role, limits, responsible owners, active or paused writes, branch and candidate revisions, verified outcomes, unresolved checks and next action. Link [durable, repeatable evidence](../../prove-it-works/SKILL.md#preserve-evidence-before-cleanup) before releasing temporary resources. Identify local-only work that a fresh clone cannot recover. Check coverage against the spec at milestones, on scope changes and before completion. Split, merge, reorder or retire tasks as evidence changes. Repair references and preserve all promised outcomes. Ask before changing the product promise.

At dispatch, handoff and integration, refresh recovery details in the same record. For each active or unfinished outcome, keep the owner, worktree, branch, last confirmed revision, known pending edits, local-only work, check status and next action. Mark unknowns. On an immediate stop, request pauses and summarise the last known state and unconfirmed writes in chat. Do no extra edits, commits or pushes to complete the checkpoint.

Within the authority granted, commit each verified unit. For unattended runs on disposable hosts, save an early recoverable checkpoint and push each completed unit to its authorised working branch before starting the next. Persist backlog updates on the integration branch or tracker. Use durable storage for the journal and evidence. If persistence is unavailable, disclose what would be lost before relying on unattended recovery. On persistent local checkouts follow the project's push cadence. These instructions grant no publishing rights.

Verify the combined outcome on the integration branch. At integration and before removing a temporary plan, follow the project index to the [specifications](../SKILL.md#preserve-technical-contracts). Check that the overview and capability descriptions agree with the combined implementation. Carry the handoff above, requirement links, integration revision and target into a durable record such as the final PR. Confirm it can be recovered without the plan. Remove only the temporary plan Bee created, keeping it out of the final diff. Preserve existing plans and tracker history. Verify the intended effects on the final target before claiming completion.
