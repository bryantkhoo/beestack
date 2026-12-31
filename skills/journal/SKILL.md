---
name: journal
description: Keep a task's decisions and evidence across runs, audit them or catch up on earlier work. Use on request or when Bee delegates journalling.
disable-model-invocation: true
---

# Journal

Read [Prose](../prose/SKILL.md). Keep one Markdown journal per task across sessions. The coordinator writes it. Workers return evidence to the coordinator. Journalling grants no permission to change the product or publish anything.

For a catch-up, find the journal, check the relevant entries against the evidence and reply. Leave the journal and project unchanged. Recording or resuming a journal alone doesn't restart the underlying work.

## Find the journal

Use the file or directory supplied by the caller or environment. If locations conflict or storage is inaccessible, report the gap and ask for a usable location for journal work. When Bee resumes a project, continue independent reconciliation from the project's shared records. Leave journal writes on hold until the original location or an explicit handoff is confirmed. Never silently switch storage or assume it persists.

With no supplied location, run this in the project. It prints the same local directory for this checkout and its linked worktrees.

```sh
test -n "$HOME" &&
common=$(git rev-parse --path-format=absolute --git-common-dir) &&
key=$(printf '%s' "$common" | git hash-object --stdin) &&
printf '%s\n' "$HOME/.local/state/beestack/$key/journals"
```

If the lookup fails, request a location. Keep journals outside the checkout. Never commit them.

- Prefer an explicit journal path or handover link. Otherwise match open journals in this project by goal, issue and branch where known. Skip retired journals unless requested. Never pick by recency alone.
- Confirm the goal and current state before appending. Ask when several matches are plausible. If a requested journal is missing, report it without creating a replacement.
- For a new task, create a private `<task-slug>.md` in the selected directory without overwriting anything. Start with the goal and any issue or branch. See the [worked example](references/example.md).

## Append as work happens

Read the latest entries before writing. If another writer is active or the file changed unexpectedly, coordinate a handover first. Append a dated run heading, the resume point and `Status: active` for each new session or takeover. Write Markdown literally so the shell cannot expand it.

Give each decision a stable ID and time. Explain the choice, what drove it, any meaningful alternative, the evidence and the outcome. Include failed attempts, reversals and open questions. For repeated experiments, record each attempt. Skip routine activity. Mark earlier events reconstructed from evidence. Correct mistakes with a new entry referencing the original.

Point to durable, sanitised evidence and identify the build checked. Keep secrets, private transcripts and raw logs out of the journal. Record missing proof explicitly.

## Audit before handing back

Check this run's entries against the available task history and actual evidence. Look for omissions and check that each result applies to the claimed build. Append corrections.

For every journalled run, request one fresh, read-only reviewer. Prefer a different provider when available and permitted. Otherwise use a fresh agent on the same host. Share only the goal, journal and relevant authorised, sanitised history and evidence. Ask it to flag unsupported claims, missed checks and questionable choices by entry ID. The reviewer must not delegate or change anything. Disclose missing history or unavailable independent review. Never present self-review as independent.

Record what was checked, whether independent review ran and what remains open by entry ID. The audit is advisory. Keep product decisions with their owner and unsupported claims open. Leave fixes and verification to the original workflow. Do not start another review cycle.

## Leave a resume point

Append the outcome and any next step. The last `Status:` line governs discovery. Use `active` for ongoing work and `paused` for a handover or blocker. When the requested work ends at review-ready PRs, report that handoff as fulfilled and keep the delivery journal paused until landing is verified. Retire with `completed` only after verifying the intended outcome on the final target, or `abandoned` on explicit instruction. Preserve the file.

Read back the last entry. If saving failed, report the gap and return the unsaved, sanitised details to the caller.

Give the journal path in the handover. Add **Attention** to the reply only for material findings, with entry IDs and the action or decision needed. In a PR, mention only issues that affect review. Omit routine journal summaries.
