---
name: review
description: Review a change for correctness and engineering quality in two independent passes. Use on explicit request or before Bee presents a PR.
disable-model-invocation: true
---

# Review

Review the requested change and return findings to the caller. Direct invocation is read-only. Leave edits, publication and merge decisions to the caller. Use [Prose](../prose/SKILL.md) for the report.

## Fix the scope

Identify the intended outcome, its source, the immediate base and the exact candidate. For a PR use its merge base and head. For local work include relevant staged, unstaged and new files. Give both reviewers the same snapshot. If it changes mid-review, identify and check the uncovered changes before claiming coverage.

Read the request, linked issue, accepted decisions and project guidance. If the requirement is missing, check what you can and mark intent unverified. Never infer the promised behaviour from the patch.

## Get two independent readings

Start two fresh reviewers in parallel when available. Give each the resolved path to [worker.md](../bee/worker.md) to read first, the scope above, project instructions, read-only access and just its own brief below. Exclude the implementer's defence, conversation history and other findings. Keep probes isolated from the checkout and from each other.

### Correctness

Trace the requirement through a real caller. Look for missing behaviour, regressions, unintended changes and tests that would pass with a broken implementation. Use [Prove it works](../prove-it-works/SKILL.md). Give a reproduction with expected and actual results or a concrete counterexample traced through the code. Label what you ran. Flag any essential check you could not perform.

For a new look, check the [source of visual direction](../bee/SKILL.md#check-the-specification-before-building). Flag an unresolved choice even when the rendering matches an agent’s own mockup. For visual requirements, independently inspect the relevant rendered states against the brief using [Prove it works](../prove-it-works/SKILL.md#check-visual-requirements). Identify any mismatch by state and viewport. If a render is missing or stale, report the specific gap. Leave matters of taste to the human reviewer.

### Engineering

For a large or mixed diff, independently [challenge the grouping](../slice/SKILL.md#recheck-grouped-changes). Name an independently verifiable split or explain why the change must stay together. Respect explicit delivery limits.

For each substantive change, follow the project documentation entry point to the [specification](../bee/SKILL.md#preserve-technical-contracts) created or updated in the diff. Check that the architecture overview still agrees. Flag missing updates and broken or absent links. Independently compare an example and a relevant boundary case with code and tests. Report missing coverage, stale claims or a contract lost during cleanup. Distinguish unverified claims from demonstrated errors.

For code, apply [engineering practice](../bee/playbooks/engineering.md) to the changed surface. Check the changed boundaries against project rules and relevant principles. Cite the rule and location for a mandatory breach. For a judgement call, trace a real caller or agreed change, show the cost this design imposes and describe a smaller remedy and its tradeoff. Skip speculative extensions, unrelated cleanup and stylistic preferences.

## Weigh the evidence

Ask each reviewer for locations, consequences and supporting evidence. No findings is a valid answer. If a reviewer is unavailable, cover the missing brief yourself where possible. Identify the missing independent check in the report. A self-check or journal audit cannot replace it.

Check each claim against the candidate. Rerun disputed reproductions where possible. Combine duplicate causes, retain distinct consequences and reject unsupported claims. Keep incomplete checks visible. Return the findings and coverage gaps. On direct invocation stop here.

## When Bee prepares a PR

Bee decides what to fix and explains consequential rejections or deferrals. Resolve confirmed in-scope defects, unmet requirements and mandatory rule violations before calling the PR ready. If blocked, name what remains open. For design concerns, weigh the cost of fixing now against deferring and the agreed scope. Keep unrelated work separate.

Route each accepted finding to the [responsible implementer](../bee/SKILL.md#coordinate-independent-work), including after integration. Bee verifies the integrated result. After any fix, compare the updated candidate with the last reviewed revision. Account for the entire intervening diff, including unrelated edits. Have both original reviewers apply their briefs to the changed lines and affected behaviour, including callers and adjacent cases. Recheck accepted findings against the updated candidate. For example, a duplicate-loan fix must still allow the first loan. Reuse prior findings for unaffected work. If the design changes materially, rerun both briefs across the affected scope.

Use a fresh independent reviewer for any unavailable reviewer or disclose the gap. If the prior revision cannot be established, review the full candidate. Repeat for subsequent edits. For recurring findings on the same evidence, apply [the continuation rules](../bee/playbooks/execute-plan.md#decide-whether-to-continue). Leave unresolved findings and unreviewed changes open.

In the PR, state what was reviewed and any gaps. Mention significant fixes with evidence, consequential tradeoffs and open concerns. A clean review needs one line. Keep detail in an existing journal when relevant. Create no separate review log.
