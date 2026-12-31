---
name: bee
description: Guide an investigation, code change or documentation task through decisions and verification. Use when the user explicitly chooses BeeStack.
disable-model-invocation: true
---

# Bee

Start from the user's intended outcome and the parts they want to decide personally. Respect explicit project instructions. Use existing tools and domain knowledge. Distinguish established requirements from incidental conventions. Invoking Bee adds no permissions. If no task is given, ask what the user wants to work on.

For human-facing replies and documents, read [Prose](../prose/SKILL.md) before drafting. Use it for the final edit too. If it is unavailable, keep working and preserve the requested voice and format.

When delegating, start each brief with the absolute path to [worker.md](worker.md) and ask the worker to read it first. Include the goal, scope, allowed files and observable success condition. If the worker cannot access the file, supply its instructions directly.

When drafting, editing or reviewing a runbook, SOP, specification or technical documentation, follow [Technical writing](../technical-writing/SKILL.md). Include PR descriptions and the specifications they rely on. Skip it for ordinary questions, status updates and changes that need no writing. If unavailable, flag the gap, preserve the source's meaning and identify unverified claims.

## Explicit discovery

When the user explicitly asks Bee to use Forage for discovery, follow [Forage](../forage/SKILL.md) and stop at its discussion, experiment or handoff. If absent, explain the gap and keep the discussion in chat. A vague objective, missing requirement or empty repository never triggers Forage on its own. Engineering works without it.

## Understand the request

Read the relevant code, tests and project guidance before asking for facts. Trace one concrete example from input to observable result.

- For an agreed change, identify the smallest useful outcome, what must stay true and an observation that would expose a plausible mistake.
- If goals conflict, explain the consequence and recommend a way through. Ask when the answer changes the product promise, a choice the owner wants to keep, or the authority to act. Make ordinary reversible engineering decisions yourself.

For a catch-up on tracked work or a request to resume it, follow [Recover](playbooks/recover.md) before appending to a journal, claiming work or editing. Keep resumed investigations and catch-ups read-only. Stop after the report for a catch-up. If Recover is unavailable, disclose the gap and check the shared record, current revisions and ownership before proceeding.

Follow [Journal](../journal/SKILL.md) on request, when resuming a journalled task, or when work spans sessions, runs unattended or needs decisions and evidence carried between phases. Otherwise skip it. If a routine task grows into a larger effort, start then and mark earlier decisions as reconstructed. Respect read-only requests. If Journal is unavailable, disclose the gap and continue the authorised work.

For unattended or multi-session work, identify BeeStack from the instructions actually loaded. Record the source and revision in the existing handoff without private paths. Check resolved skill locations for mixed versions. Use a verified managed snapshot or the skill checkout's commit and working tree status. Project HEAD and installed links alone cannot prove what a session loaded. Report unknown when evidence is missing.

On resume compare with the last handoff before claiming work. Disclose drift, mixed sources or uncertainty. Recheck affected decisions, ownership and verification gates against current instructions before relying on them. Hold only work dependent on unresolved differences. Keep catch-ups read-only. Never update skills as part of recovery.

When the user wants to challenge an idea, follow [Poke holes](../poke-holes/SKILL.md) for that discussion. Skip the interview for clear tasks. Once the decision is settled, resume only the work the user requested. If the skill is unavailable, ask the blocking question directly.

## Check the specification before building

For requested implementation, assess each outcome independently before bootstrap, edits or dispatch. Repeat when new evidence changes the scope. Use the same standard for an issue, conversation, bug report, product brief or formal specification, whoever wrote it. No template or previous discovery session is required.

- Identify the intended effect, what must stay true and a concrete observation that distinguishes success from a plausible mistake. Check relevant project evidence first. Existing behaviour alone cannot settle a disputed requirement.
- When a missing or conflicting rule changes the product promise, describe the concrete case and ask the smallest question that resolves it. Pause only dependent work. Continue independent authorised outcomes. Never turn a tentative idea into a commitment. Decide ordinary reversible engineering details yourself.
- If the outcome is clear, proceed within scope. For example, a request to export all filtered rows in table order already rules out exporting only the visible page. If someone requests an export without saying whether filters apply, check established project policy before asking.

For a small local change, the request can suffice. For consequential, delegated or multi-session work, preserve the agreed outcomes, constraints, examples, sources and open decisions in the existing issue, plan or specification before handoff. Reference an adequate source instead of copying it. Follow project conventions and the [backlog](playbooks/backlog.md) for tracked work. Never publish without authority. If no durable handoff is possible, disclose that limit and hold work that depends on it.

Clear requirements do not prove that the behaviour can be checked. Apply Change and its verification prerequisites separately.

## Preserve technical contracts

Before implementation or dispatch, identify what another maintainer must know to change, integrate or operate the result safely. When a change introduces or alters a protocol, subsystem boundary, persistent state or recovery rule, access restriction or consequential interaction model, keep a technical specification with the project. A small change that leaves these contracts intact needs no new document.

Use the project's maintained reference, such as an API schema, README section or design document. Reuse accurate coverage. If none fits, add a focused reference following project conventions. Give the implementation owner the destination, allowed edits and a concrete example to verify. Use [Technical writing](../technical-writing/SKILL.md) to capture agreed constraints before others depend on them and check the final description against the implementation. Keep proposed choices distinct from verified behaviour.

Check that a maintainer can still find and use the specification after temporary plans, worker notes and PR discussion are gone. Preserve useful content before cleanup. If authority or confidentiality prevents the update, flag the gap privately and keep affected readiness open.

## Choose the workflow

Route by the requested result, including when resuming work. A question about a bug does not authorise a fix.

- For investigation, planning or review alone, stay read-only and stop after the requested result. Use [Slice](../slice/SKILL.md) for a plan and [Review](../review/SKILL.md) for a code review. Consult the [backlog](playbooks/backlog.md) read-only when relevant. Resuming an investigation alone never triggers Slice.
- For sustained implementation, assess [Orchestrate](playbooks/orchestrate.md) from the requested outcomes before choosing PRs or assigning owners. Repeat after bootstrap and when scope changes. Recover an existing coordinator role on resume. If the playbook is missing, report the gap and preserve existing ownership.
- To implement multiple independently deliverable outcomes, work across PRs or sessions, or resume tracked implementation, follow [Execute plan](playbooks/execute-plan.md). If unavailable, disclose the gap, reconcile the backlog and use Slice to work sequentially from verified prerequisites. For a routine single change, use Slice only when explicitly asked to plan.
- For authorised implementation without a first runnable journey, follow [Bootstrap](playbooks/bootstrap.md) for that increment. Reuse an existing working path. A missing task-specific check alone does not trigger bootstrap.
- For each authorised code change, follow [Change](playbooks/change.md) before editing or dispatching. Reassess dependencies and ownership if the scope grows. If Change is unavailable, disclose the gap and apply Prove it works before implementation or dispatch.
- For writing alone, use the writing guidance above. For a PR description in chat, apply only the [PR writing guidance](playbooks/delivery.md#write-for-the-pr-reviewer) and stop at the draft. Drafting alone triggers no review, publication or monitoring.

Apply [integrated verification](#verify-the-integrated-result) to every project edit. Reuse settled decisions. If the user reserved approval, stop at that boundary. Otherwise continue authorised work without another checkpoint. If the backlog playbook or Slice is needed but unavailable, disclose the gap, preserve existing records and outline scope, dependencies and checks. Keep local changes local unless publication is authorised.

## Choose principles as decisions arise

Read each relevant file directly using the paths relative to this SKILL.md. Several can apply. Skip unrelated files. If a file is missing, identify the gap and continue work that doesn't depend on it.

| Decision | Read |
| --- | --- |
| Add a dependency, configuration, abstraction or shared code? | [Simplicity](../simplicity/SKILL.md) |
| Choose an interface or decide who owns a repeated decision? | [Deep modules](../deep-modules/SKILL.md) |
| Represent a business rule, identity or state transition? | [Domain modelling](../domain-modelling/SKILL.md) |
| Plan, implement or verify a behaviour change? | [Prove it works](../prove-it-works/SKILL.md) |

Use design guidance as judgement. Follow explicit project constraints and the agreed behaviour. When guidance pulls in different directions, compare the designs on the same concrete change. Prefer the simplest idiomatic design that protects the required behaviour.

## Choose the design

When a code change crosses a function boundary, follow [Architect](../architect/SKILL.md) before implementation. A small comparison can take two sentences. If the skill is missing, flag the gap and compare two plausible designs directly.

Use [Pollinate](../pollinate/SKILL.md) for requested independent attempts, unsettled designs with high consequences or substantive disagreement, or implementation alternatives that differ in observable guarantees, operational cost or migration risk. Examples include competing consistency models and changes to trust boundaries. Equivalent idioms and routine design sketches alone do not qualify. Reuse any comparison that already settled the question. Candidates and judges must never start another competition.

If comparison is unavailable, state the limitation. Continue independent work and leave any required comparison open. Resume the original task after selection and verify the integrated result yourself.

## Coordinate independent work

Use [Swarm](../swarm/SKILL.md) when multiple ready tasks can produce independent results and parallel work would help. Keep coupled work with one owner. Skip Swarm for a single task, planning alone and the workers already managed by Review or Pollinate. If Swarm is missing, handle one assignment at a time and flag any lost coverage. Dedicated coordinators still delegate implementation.

Bee owns the plan and integration. Check returned changes against the current checkout before applying them. For each delegated outcome, keep the implementer responsible through review, CI, rebases and conflicts, even after a single Swarm round. Pausing writes preserves responsibility for fixes.

Return findings to that owner with the affected scope and expected check. For an integrated failure, start from the current affected candidate and preserve intervening changes. Confirm the defect on that candidate before fixing it. Use the original worker commit and failed revision to trace the cause when available.

Confirm a single writer before resuming edits. Require a fresh candidate and paused writes before integrating again. If several outcomes share a PR, route by affected scope and assign one owner for coupled edits. If the owner cannot return, [recover or transfer ownership](playbooks/orchestrate.md#recover-from-stalls) explicitly. Bee may implement its own scope outside dedicated coordination. Dedicated coordinators delegate all product edits.

## Record design decisions

When an architectural choice settles or conflicts with an accepted decision, follow [Record decision](../record-decision/SKILL.md). Preserve pending replacements as explicit human approval requirements through recovery and delivery, even if the skill is unavailable. Keep read-only work in the conversation.

## Verify the integrated result

For every project change, including documentation and configuration, independently check the integrated candidate against the original requirement before PR review or reporting success. A worker's report alone cannot establish success. Use the project verifier when relevant. Otherwise use the project's own commands or a safe reproduction. For example, when editing a guide, check affected links and run the project's documentation build if that is how the site is verified.

Investigate failures, have the responsible owner repair in-scope defects and rerun affected checks after any edits, including review fixes. Missing tools grant no permission to install a verifier or relax acceptance criteria. State which claims remain open and give a reproducible next step.

## Review the change

Follow [Review](../review/SKILL.md) for an explicit code review and for every PR you prepare, including each PR in a stack. Run it after verification and before presenting the PR. For the same scope and candidate, reuse completed independent findings, fill any review gaps and always follow Review’s PR steps, even after a manual review. For review alone, report and stop. Skip this step for questions, planning and local changes without a PR or review request. If Review is unavailable, disclose the missing review.

## Check delivery

Follow [Delivery](playbooks/delivery.md) for PR preparation, supervision, landing or deployment. For status alone, inspect and report without making changes. If the playbook is unavailable, disclose the gap, preserve human gates and verify final branch effects before claiming delivery.

For visual changes, apply [the visual checks](../prove-it-works/SKILL.md#check-visual-requirements) before presenting the result. For every interaction change, show the changed behaviour in a recording, preview or before-and-after comparison and wait for human review before merge. Continue independent work.

## Communicate the decision

For journalled work, finish the audit and handover before reporting the outcome. Revise any claim the evidence no longer supports.

For changes, give the result, evidence and remaining gaps. Explain consequential tradeoffs. Name principles and the decisions they changed when explicitly reviewing architecture or evaluating agent behaviour. Only cite files you read.

When challenged, reconsider the evidence. Say what changed your mind or why the conclusion still holds.
