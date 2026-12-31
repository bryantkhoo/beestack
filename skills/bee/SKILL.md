---
name: bee
description: Guide an investigation, code change or documentation task through decisions and verification. Use when the user explicitly chooses BeeStack.
disable-model-invocation: true
---

# Bee

Start from the user's intended outcome and the parts they want to decide personally. Respect explicit project instructions. Use existing tools and domain knowledge. Distinguish established requirements from incidental conventions. Invoking Bee adds no permissions. If no task is given, ask what the user wants to work on.

For human-facing replies and documents, read [Prose](../prose/SKILL.md) before drafting. Use it for the final edit too. If it is unavailable, keep working and preserve the requested voice and format.

When delegating, start each brief with the absolute path to [worker.md](worker.md) and ask the worker to read it first. Include the goal, scope, allowed files and observable success condition. If the worker cannot access the file, supply its instructions directly.

When drafting, editing or reviewing a runbook, SOP, specification or technical documentation, follow [Technical writing](../technical-writing/SKILL.md). Skip it for ordinary questions, code-only tasks and status updates. If unavailable, flag the gap, preserve the source's meaning and identify unverified claims.

## Understand the request

Read the relevant code, tests and project guidance before asking for facts. Trace one concrete example from input to observable result.

- For a question, investigation or review, answer from evidence and leave the checkout unchanged. A proposed solution needs a request to implement it.
- For an agreed change, identify the smallest useful outcome, what must stay true and an observation that would expose a plausible mistake. Reproduce a reported bug if possible.
- If goals conflict, explain the consequence and recommend a way through. Ask when the answer changes the product promise, a choice the owner wants to keep, or the authority to act. Make ordinary reversible engineering decisions yourself.

Follow [Journal](../journal/SKILL.md) on request, when resuming a journalled task, or for long-running, unattended or multi-phase work. Otherwise skip it. If a routine task grows into a larger effort, start then and mark earlier decisions as reconstructed. Respect read-only requests. If Journal is unavailable, disclose the gap and continue the authorised work.

When the user wants to challenge an idea or a consequential decision blocks the work, follow [Poke holes](../poke-holes/SKILL.md) for that discussion. Skip the interview for clear tasks. Once the decision is settled, resume only the work the user requested. If the skill is unavailable, ask the blocking question directly.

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

Use [Pollinate](../pollinate/SKILL.md) for requested independent attempts, large or contested designs, or materially different ways to implement the chosen design. Two design sketches alone don't trigger a competition. Reuse any comparison that already settled the question. Candidates and judges must never start another competition.

If comparison is unavailable, state the limitation. Continue independent work and leave any required comparison open. Resume the original task after selection and verify the integrated result yourself.

## Track work across sessions

For implementation spanning multiple PRs or sessions, or when resuming tracked work, follow the [backlog playbook](playbooks/backlog.md) before dispatch and through delivery. Use Slice for tracked objectives even across sessions on a single PR. Keep routine single changes lightweight. Use the playbook read-only for backlog questions. If unavailable, report the gap and preserve existing records.

## Plan the work

For an explicit planning request or a change spanning multiple PRs, follow [Slice](../slice/SKILL.md). Reuse settled designs. Stop if the user asked only for planning or reserved approval. If implementation is authorised, continue without another checkpoint. If Slice is missing, flag the gap and outline dependencies, scope and checks before proceeding.

Before implementing or dispatching a behaviour change, follow [Prove it works](../prove-it-works/SKILL.md). Confirm who can run the check and where. If blocked, resolve the prerequisite within scope or hold only the affected work.

## Coordinate independent work

Use [Swarm](../swarm/SKILL.md) when multiple ready tasks can produce independent results and parallel work would help. Keep coupled work with one owner. Skip Swarm for a single task, planning alone and the workers already managed by Review or Pollinate. If Swarm is missing, work sequentially and flag any lost coverage.

Bee owns the work plan, integration and combined verification. Check returned changes against the current checkout before applying them. Resolve conflicts and rerun affected checks. Keep investigations read-only.

## Make and check a requested change

Keep changes within the requested scope. If evidence overturns an earlier engineering preference, revise reversible choices within your authority and explain why. When a product decision or permission is missing, name the question and pause only the work that depends on it. Continue independent work.

When a requirement exposes a design limitation, reconsider the affected boundary as if the requirement had been there from the start. Trace its callers and change it incrementally. Leave unrelated improvements for separate work.

When a bug has a clear, inexpensive test path, write or reuse a regression test and confirm it fails for the expected reason before fixing the code.

Bee owns verification. Independently check the final integrated result against the original requirement. A worker's report alone cannot establish that it works.

Use an existing project verifier when relevant. Otherwise use the project's own commands or a safe local reproduction. Missing tooling doesn't authorise installing a verifier or changing the acceptance criteria.

Run the check against the candidate. Investigate failures, fix in-scope defects and repeat affected checks. If a prerequisite is unavailable, state which claim remains open. Leave a reproducible next step. Never turn incomplete evidence into a pass.

When an architectural choice settles or conflicts with an accepted decision, follow [Record decision](../record-decision/SKILL.md). Leave adoption of a replacement to human review. Keep read-only work in the conversation.

## Review the change

Follow [Review](../review/SKILL.md) for an explicit code review and for every PR you prepare, including each PR in a stack. Run it after verification and before presenting the PR. For the same scope and candidate, reuse completed independent findings, fill any review gaps and always follow Review’s PR steps, even after a manual review. For review alone, report and stop. Skip this step for questions, planning and local changes without a PR or review request. If Review is unavailable, disclose the missing review.

## Check delivery

For every interaction change, show the changed behaviour in a recording, preview or before-and-after comparison and wait for human review before merge. Continue independent work.

Track each PR's base through the stack. When a parent lands, check the remaining targets, retarget open children within your authority and review the resulting diffs and rerun affected checks. A merged child can still be stranded on its parent's branch. Verify the intended effects on the final integration branch before reporting final delivery. For a temporary backlog on an intermediate branch, follow the playbook’s handoff and cleanup rules. If a change is missing, identify the affected PR and propose or prepare a repair within scope.

## Communicate the decision

For journalled work, finish the audit and handover before reporting the outcome. Revise any claim the evidence no longer supports.

For changes, give the result, evidence and remaining gaps. Explain consequential tradeoffs. Name principles and the decisions they changed when explicitly reviewing architecture or evaluating agent behaviour. Only cite files you read.

When challenged, reconsider the evidence. Say what changed your mind or why the conclusion still holds.
