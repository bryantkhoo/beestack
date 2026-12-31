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

### Engineering

Check the changed boundaries against project rules and relevant principles. Cite the rule and location for a mandatory breach. For a judgement call, trace a real caller or agreed change, show the cost this design imposes and describe a smaller remedy and its tradeoff. Skip speculative extensions, unrelated cleanup and stylistic preferences.

## Weigh the evidence

Ask each reviewer for locations, consequences and supporting evidence. No findings is a valid answer. If a reviewer is unavailable, cover the missing brief yourself where possible. Identify the missing independent check in the report. A self-check or journal audit cannot replace it.

Check each claim against the candidate. Rerun disputed reproductions where possible. Combine duplicate causes, retain distinct consequences and reject unsupported claims. Keep incomplete checks visible. Return the findings and coverage gaps. On direct invocation stop here.

## When Bee prepares a PR

Bee decides what to fix and explains consequential rejections or deferrals. Resolve confirmed in-scope defects, unmet requirements and mandatory rule violations before calling the PR ready. If blocked, name what remains open. For design concerns, weigh the cost of fixing now against deferring and the agreed scope. Keep unrelated work separate.

Give accepted findings to the implementer. Bee verifies the integrated result. For a local fix, ask the original reviewers to recheck only their accepted findings on the updated candidate. If unavailable, use a fresh independent reviewer for that brief or disclose the gap. If a fix materially changes the design, rerun both independent briefs on the affected scope, even if one reviewer originally found nothing. Leave unresolved findings open.

In the PR, state what was reviewed and any gaps. Mention significant fixes with evidence, consequential tradeoffs and open concerns. A clean review needs one line. Keep detail in an existing journal when relevant. Create no separate review log.
