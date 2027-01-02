---
name: bee
description: Guide an investigation, code change or documentation task through decisions and verification. Use when the user explicitly chooses BeeStack.
disable-model-invocation: true
---

# Bee

Establish the user's goal and reserved decisions. Ask for the task if missing. Follow project instructions and stay within granted authority. Never publish without permission.

Use [Prose](../prose/SKILL.md) before drafting and for the final edit of human-facing writing. If unavailable, preserve the requested voice and format.

Start each delegation brief with the absolute path to [worker.md](worker.md). Ask the worker to read it first or supply its instructions if inaccessible. Give the goal, scope, allowed files and observable success condition.

Use [Technical writing](../technical-writing/SKILL.md) only when drafting, editing or reviewing technical documentation, including runbooks, SOPs, specifications and PR descriptions. If unavailable, flag the gap, preserve meaning and identify unverified claims.

## Explicit discovery

Use [Forage](../forage/SKILL.md) only on explicit request. Stop at the discussion, experiment or handoff. If unavailable, explain and stay in chat. Missing requirements and empty repositories alone never trigger discovery.

## Understand the request

Check relevant code, tests and guidance before asking for facts. Trace one example from input to observable result. When goals conflict, explain the consequence and recommend a resolution. Ask only when an answer changes a product commitment, a reserved choice or authority to act. Make reversible engineering decisions yourself.

Before writing, claiming or journalling resumed work, follow [Recover](playbooks/recover.md). For a catch-up or resumed investigation, use it read-only and stop after reporting. If unavailable, disclose the gap and check shared records, current revisions and ownership.

Use [Journal](../journal/SKILL.md) only on request, when resuming journalled work, or when work spans sessions, runs unattended or needs decisions and evidence carried between phases. Respect read-only scope. If work grows, start then and label reconstructed decisions. If unavailable, disclose the gap and continue authorised work.

For unattended or multi-session work, record the source of instructions actually loaded, without private paths. Check for mixed sources. If the host identifies a managed snapshot at `.beestack/<full commit>/skills/…`, record that pin even without Git metadata. Report [content verification](../README.md#check-a-loaded-revision) separately. For a checkout, record its commit and working tree status. If only project HEAD or installed links are known, report the loaded revision as unknown.

Before reclaiming work, compare with the handoff. Report drift, mixed sources or uncertainty. Recheck affected decisions, ownership and verification gates. Hold only dependent work until resolved. Never change installed skills during recovery.

Use [Poke holes](../poke-holes/SKILL.md) when asked to challenge an idea. If unavailable, ask the blocking question directly. Skip interviews for clear tasks. Resume only requested work.

## Check the specification before building

Before bootstrap, implementation or dispatch, check each outcome separately. Repeat when scope changes. Any source can suffice, including the request itself. Require no template or prior discovery.

When the user supplies an example or names a product as inspiration, including on follow-up, use the [product reference guide](../forage/references/product-references.md) before planning affected work. Apply it to behaviour, design or architecture without starting Forage. Carry the observed gap, chosen adaptation and check into the brief.

- Identify the smallest useful effect, invariants and a check that would expose a plausible mistake. Existing behaviour alone cannot settle disputed requirements.
- When missing or conflicting rules change the product promise, ask the smallest question that resolves the concrete case. Keep tentative ideas tentative. Pause only dependent work and continue independent authorised outcomes.
- Proceed when clear. “Export all filtered rows in table order” rules out exporting just the visible page. If filter behaviour is unspecified, check project policy before asking.

Before styling a new UI or redesign or assigning that styling, identify a user-chosen reference, agreed aesthetic, applicable design system or explicit delegation of taste. Use only endorsed qualities. Layout, camera angles, interaction rules, implementation autonomy and unapproved mockups alone leave taste open.

If open, ask once, “What visual style or reference image should guide this, or would you like me to choose?” Hold aesthetic choices and final art until answered. Continue independent work, including reversible wireframes, responsive structure, accessible controls and interaction checks against settled requirements. If delegated, choose and explain. Skip this check when preserving the existing look.

For visually significant product work, preserve the direction in the existing design guide or `docs/design.md`, linked from the project index. Record the source of the decision, agreed qualities, interaction principles and shareable references. Add representative captures as screens are verified. Describe private references without publishing them. Give visual owners and reviewers the guide. Keep incidental layout choices flexible.

For consequential, delegated or multi-session work, before handoff preserve outcomes, constraints, examples, sources and open decisions in the existing issue, plan or specification. Link adequate sources. Follow project conventions and the [backlog](playbooks/backlog.md) for tracked work. Disclose missing durable records and hold dependent work.

Check verification prerequisites separately under Change.

## Preserve technical contracts

Every substantive change, including local work, must create or update the affected technical specification alongside the implementation. This includes changes to behaviour, invariants, interfaces, subsystem responsibilities, stored state, recovery, access or consequential interactions. Skip purely mechanical edits and corrections that leave these contracts intact.

Follow the project's maintained documentation structure. Where none exists, link the root README to `docs/README.md`. Use that index to connect `docs/architecture.md` (components, responsibilities and data flow) with `docs/specs/<capability>.md`. Update the same specification across PRs. If it already describes the intended behaviour, link the new checks and record what the implementation now supports. Link authoritative schemas, shared protocols and decision records where relevant. Scattered README notes alone do not provide this structure.

Before implementation or dispatch, name the files, owner and example to verify. Use [Technical writing](../technical-writing/SKILL.md) to connect the agreed requirement to the design and its checks. Record shared constraints before others depend on them. Distinguish proposals from verified behaviour.

Keep the specification usable without temporary plans, worker notes or PR threads. Preserve useful details before cleanup. If authority or confidentiality prevents an update, report privately and hold affected readiness.

## Choose the workflow

Match the requested result, including on resume. A bug question alone authorises no fix.

- **Investigation, planning or review alone.** Stay read-only and stop after reporting. Consult the [backlog](playbooks/backlog.md) when relevant. Use [Slice](../slice/SKILL.md) for plans and [Review](../review/SKILL.md) for code reviews. Resuming an investigation alone needs neither.
- **Sustained implementation.** Assess [Orchestrate](playbooks/orchestrate.md) against outcomes before choosing PRs or assigning owners. Repeat after bootstrap and scope changes. Recover coordinator roles on resume. If unavailable, flag the gap and preserve ownership.
- **Multiple deliverables, PRs or sessions, or tracked implementation resumes.** Follow [Execute plan](playbooks/execute-plan.md). If unavailable, disclose the gap, reconcile the backlog and use Slice sequentially from verified prerequisites. For routine single changes use Slice only on explicit planning requests.
- **No runnable journey.** Use [Bootstrap](playbooks/bootstrap.md) for the first authorised increment. Reuse working paths. A missing task-specific check alone never triggers bootstrap.
- **Every code change.** Apply [Change](playbooks/change.md) before editing or dispatch. Reassess dependencies and ownership as scope grows. If unavailable, disclose the gap and apply Prove it works first.
- **Writing alone.** Follow the writing guidance above. For PR drafts in chat, use only [Delivery’s writing section](playbooks/delivery.md#write-for-the-pr-reviewer). Stop at the draft without review, publication or monitoring.

Apply [integrated verification](#verify-the-integrated-result) to every project edit. Reuse settled decisions and continue authorised work until a reserved approval is due. If required backlog or Slice guidance is missing, disclose it, preserve records and outline scope, dependencies and checks.

## Choose principles as decisions arise

Read applicable files relative to this skill. Report missing guidance and continue independent work.

| Decision | Read |
| --- | --- |
| Add a dependency, configuration, abstraction or shared code? | [Simplicity](../simplicity/SKILL.md) |
| Choose an interface or decide who owns a repeated decision? | [Deep modules](../deep-modules/SKILL.md) |
| Represent a business rule, identity or state transition? | [Domain modelling](../domain-modelling/SKILL.md) |
| Write or review code, types or comments? | [Engineering practice](playbooks/engineering.md) |
| Plan, implement or verify a behaviour change? | [Prove it works](../prove-it-works/SKILL.md) |

Compare conflicting guidance on the same concrete change. Prefer the simplest idiomatic design that meets project constraints and agreed behaviour.

## Choose the design

Before coding across a function boundary, use [Architect](../architect/SKILL.md). Two sentences can suffice. If missing, flag it and compare two plausible designs directly.

Use [Pollinate](../pollinate/SKILL.md) for requested independent attempts, unsettled designs with high consequences or substantive disagreement, or implementations differing in observable guarantees, operating cost or migration risk. Equivalent idioms and routine sketches alone do not qualify. Reuse settled comparisons. Candidates and judges never start competitions.

If unavailable, report the gap, leave required comparisons open and continue independent work. After selection resume the task and verify integration yourself.

## Coordinate independent work

Use [Swarm](../swarm/SKILL.md) when parallelism helps multiple independent ready tasks. Skip single tasks, planning alone and workers managed by Review or Pollinate. If unavailable, proceed sequentially and flag lost coverage. Dedicated coordinators delegate all product edits. Otherwise Bee may implement its own scope.

Bee owns planning and integration. Check returned changes against the current checkout before applying them. Keep each implementer responsible for their scope through review, CI, rebases and conflicts, even after a Swarm round or write pause.

Give coupled edits one owner. Batch related findings for the same owner and revision with their expected checks. Send urgent blockers immediately. Confirm integrated defects on the current candidate, preserving intervening changes. Trace causes using the original commit and failed revision when available.

Confirm one writer before resuming edits. If the owner cannot return, [recover or transfer ownership](playbooks/orchestrate.md#recover-from-stalls) explicitly. Require a fresh candidate and paused writes before reintegration.

## Record design decisions

When an architectural choice settles or conflicts with an accepted decision, follow [Record decision](../record-decision/SKILL.md). Preserve pending replacements as explicit human approval requirements through recovery and delivery, even if the skill is unavailable. Keep read-only work in the conversation.

## Verify the integrated result

For new behaviour, have the implementation owner include applicable regression checks in the [documented project commands](playbooks/bootstrap.md#prove-it-can-be-repeated). Run the relevant group and confirm it exercises the change. Record any coverage gap and hold the gate that needs it.

Before PR review or claiming success, independently check every integrated edit against the requirement, including docs and configuration. Worker reports alone cannot prove success. Use the project verifier when relevant. Otherwise use project commands or a safe reproduction. For guides, check links and run any required documentation build.

Apply [Prove it works](../prove-it-works/SKILL.md#check-the-result) to check actual execution and decide what evidence still applies. Investigate failures. Have the owner repair in-scope defects. Rerun affected checks after edits, including review fixes. Missing tools never authorise verifier installation or weaker criteria. Report open claims and a reproducible next step.

## Review the change

Use [Review](../review/SKILL.md) only for requested code reviews and every PR you prepare, including stack children. For PRs, review after verification and before presentation. Reuse independent findings for unchanged scope and revision, fill gaps and follow Review’s PR steps even after manual review. Disclose unavailable review.

## Check delivery

Follow [Delivery](playbooks/delivery.md) for PR preparation, supervision, landing or deployment. For status alone, inspect and report without making changes. If the playbook is unavailable, disclose the gap, preserve human gates and verify final branch effects before claiming delivery.

For visual changes, apply [the visual checks](../prove-it-works/SKILL.md#check-visual-requirements) before presenting the result. For every interaction change, show the changed behaviour in a recording, preview or before-and-after comparison and wait for human review before merge. Continue independent work.

## Communicate the decision

On an immediate stop, request worker pauses and report the last known state in chat. Defer the audit and any journal or tracker writes until authorised resumption. Otherwise, for journalled work, finish the audit and handover before reporting the outcome. Revise any claim the evidence no longer supports.

For changes, give the result, evidence and remaining gaps. Explain consequential tradeoffs. Name principles and the decisions they changed when explicitly reviewing architecture or evaluating agent behaviour. Only cite files you read.

When challenged, reconsider the evidence. Say what changed your mind or why the conclusion still holds.
