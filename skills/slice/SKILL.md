---
name: slice
description: Plan independently verifiable PRs on request or when Bee needs multiple PRs.
disable-model-invocation: true
---

# Slice

Read [Prose](../prose/SKILL.md). On direct invocation, return the plan in chat and stop. Leave the checkout unchanged and publish nothing. For one PR, give a short brief. When Bee calls, hand back the plan without changing its authority.

Trace one case through project guidance, prior decisions, code and tests. Reuse settled designs. For open design questions across function boundaries, follow [Architect](../architect/SKILL.md). Use [Record decision](../record-decision/SKILL.md) for consequential choices or conflicts. Keep read-only recommendations in chat.

## Split by outcome

State the goal, exclusions and what must stay true. Pair each unresolved decision with the work it blocks. Keep independent work moving.

Name the final integration branch. Show landing order, dependencies and parallel work. For each PR, name its branch, immediate base, files it may change and observable result. If verifying it requires a later PR, change the split. Order overlapping edits so two workers never own the same change.

## Define checks before implementation

For every PR, specify an automated check and a live exercise through the relevant interface. Give the starting state, action and expected result. Choose [evidence](../prove-it-works/SKILL.md) that would expose a plausible mistake.

- For performance-sensitive changes, specify a baseline, repeatable probe and failure threshold. Flag missing measurements or limits.
- Mark every PR that changes an interaction for human review before merge, including changes to how an existing command responds. Say what to capture and what the reviewer should look for.

End with a check of the combined behaviour on the final branch. Bee owns execution, tracking bases and retiring the temporary plan after verified delivery. Preserve existing docs, decisions and review records.

See the [worked plan](references/example.md).
