---
name: review
description: Review a change for correctness and engineering quality with independent coverage matched to risk. Use on explicit request or before Bee presents a PR.
disable-model-invocation: true
---

# Review

Review the requested change and return findings to the caller. Direct invocation is read-only. Leave edits, publication and merge decisions to the caller. Use [Prose](../prose/SKILL.md) for the report.

## Fix the scope

Identify the intended outcome, its source, the immediate base and the exact candidate. For a PR use its merge base and head. For local work include relevant staged, unstaged and new files. Give reviewers the same snapshot. If it changes mid-review, identify and check the uncovered changes before claiming coverage.

Read the request, linked issue, accepted decisions and project guidance. If the requirement is missing, check what you can and mark intent unverified. Never infer the promised behaviour from the patch.

## Choose independent coverage

Follow stricter project or user requirements. Use two fresh reviewers for strict or two-pass reviews and high or uncertain risk. Separate correctness from engineering. Examples include permissions, private data, payments, durable writes, concurrent state and timing-sensitive gestures. Judge the possible failure across the whole diff.

Otherwise use one independent reviewer covering both briefs. For purely mechanical or prose-only PRs Bee may check both directly only when behaviour, contracts, examples and operating instructions are unchanged and no higher coverage applies, including stack requirements. State the choice and why. Escalate when findings or edits raise risk.

Run separate reviews concurrently when capacity permits. Give each the resolved path to [worker.md](../bee/worker.md) to read first, the scope above, project instructions, read-only access and its assigned brief or briefs below. Exclude the implementer's defence, conversation history and other findings. Keep probes isolated from the checkout and from each other.

### Correctness

Trace the requirement through a real caller. Look for missing behaviour, regressions and tests that would pass with a broken implementation. Check whether the expected answer depends on the same decision as the actual result. Use [Prove it works](../prove-it-works/SKILL.md). Give a reproduction with expected and actual results or a concrete counterexample traced through the code. Label what you ran. Flag any essential check you could not perform.

For a consequential action, try the intended input and a nearby input that must do nothing or target something else. Vary focus, modifiers or timing. Check what the client sent and what actually changed, including after recovery when relevant.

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

Send findings to the [owner](../bee/SKILL.md#coordinate-independent-work). Bee verifies the integrated fix. Reassess risk across the full candidate. Require a full reading for each newly required independent brief. Give returning reviewers the last reviewed commit, current candidate, their own open findings and changed contracts. Start with the entire intervening diff, affected callers and adjacent cases. Expand wherever dependencies or changed assumptions invalidate earlier coverage. Reuse findings only for unchanged scope with the required independence. For a changed design recheck both briefs across its effects.

Replace unavailable reviewers or disclose the gap and hold readiness when independence is required. If the prior revision cannot be established, review the full candidate. Repeat for subsequent edits. For recurring findings on the same evidence, apply [the continuation rules](../bee/playbooks/execute-plan.md#decide-whether-to-continue). Leave unresolved findings and unreviewed changes open.

In the PR, state what was reviewed and any gaps. Mention significant fixes with evidence, consequential tradeoffs and open concerns. A clean review needs one line. Keep detail in an existing journal when relevant. Create no separate review log.
