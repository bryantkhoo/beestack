---
name: slice
description: Map a goal to dependent outcomes and plan verifiable PRs for the work being taken up.
disable-model-invocation: true
---

# Slice

Read [Prose](../prose/SKILL.md). On direct invocation, return the plan in chat and stop. Leave the checkout unchanged and publish nothing. For one PR, give a short brief. When Bee calls, hand back the plan without changing its authority.

Trace one case through project guidance, prior decisions, code and tests. Reuse settled designs. For open design questions across function boundaries, follow [Architect](../architect/SKILL.md). Use [Record decision](../record-decision/SKILL.md) for consequential choices or conflicts. Keep read-only recommendations in chat.

## Split by outcome

State the goal, exclusions and what must stay true. Pair each unresolved decision with the work it blocks. Keep independent work moving.

Plan one coherent decision per PR. Keep the behaviour, specs, checks and evidence together. Group changes when a reviewer can accept and safely roll them back together and a split would duplicate the same contract or verification. Separate independent user goals, risks or rollback decisions. Respect explicit delivery limits.

## Recheck grouped changes

Before dispatch, when interfaces settle and on the actual diff, check for multiple behaviours even with one owner. Inspect authored changes separately from generated output. Size prompts scrutiny and never forces a split.

Try a split. A preference editor and its save acknowledgement share one correctness check. A separately useful avatar editor should not delay a playable table. Removability alone settles neither case.

For large groups, name the smallest useful change that passes on its own base. Split independently useful extras unless doing so creates a concrete integration or rollback risk. Shared files or a common milestone alone do not justify grouping. Explain retained groups, reading order and checks.

## Map the scope

For a multi-session objective, map the whole agreed scope first. Return a lightweight index of stable IDs, observable outcomes, requirement references and genuine prerequisites to Bee. Check for missing requirements, unknown dependency IDs and cycles. Fix the split or surface unresolved dependencies before recommending work. Preserve existing IDs and identify independent outcomes.

Expand only the work Bee is taking up now into the PR plan below. Defer file lists, branch choices and detailed checks for later outcomes. On a direct planning request, honour the requested depth, including a full PR breakdown when explicitly requested. Bee owns persistence and progress updates.

## Plan the selected work

Name the final integration branch. Show landing order, dependencies and parallel work. For each PR, name its branch, immediate base, files it may change and observable result. If verifying it requires a later PR, change the split. For each substantive PR, include the [specification](../bee/SKILL.md#preserve-technical-contracts) to create or update, its owner and an example to verify. Include affected index and architecture files in scope. Order overlapping writes while independent work proceeds.

## Define checks before implementation

For every planned PR, specify an automated check and a live exercise through the relevant interface. Give the starting state, action and expected result. Choose [evidence](../prove-it-works/SKILL.md) that would expose a plausible mistake. State [when each check is due](../prove-it-works/SKILL.md#decide-when-evidence-is-due). Establish missing start capabilities before the affected work. For later evidence, record the handoff, any missing tester or capability and how to confirm the result. Keep unrelated work independent.

- For reference-inspired work, name the observed gap, the quality to preserve and a case that would expose a superficial match. Keep unsupported assumptions explicit.
- For performance-sensitive changes, specify a baseline, repeatable probe and failure threshold. Flag missing measurements or limits.
- For visual work, carry the agreed experience into the brief. Name the state, viewport and visible relationships that must hold. Specify a plausible rendering that would fail even if the journey succeeds. Include an early preview when later work depends on the layout.
- Mark every PR that changes an interaction for human review before merge, including changes to how an existing command responds. Say what to capture and what the reviewer should look for.

End with a check of the combined behaviour on the final branch. Bee owns execution, tracking bases and retiring the temporary plan after verified delivery. Preserve existing docs, decisions and review records.

See the [worked plan](references/example.md).
