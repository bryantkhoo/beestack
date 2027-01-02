# Working with Bee

Choose a task in a project you can run locally. Start with a question if you want to understand the behaviour before changing it.

| Claude Code | Codex |
| --- | --- |
| `/bee Why does a repeat request create two loans?` | `$bee Why does a repeat request create two loans?` |
| `/bee Fix duplicate loans and verify the stored result.` | `$bee Fix duplicate loans and verify the stored result.` |

## Pin and check a release

Use Git and Python 3.10+ on a POSIX system. From a trusted BeeStack checkout, set `ROOT` to an existing project directory or your home directory. Choose `codex`, `claude` or `both`. Use one installer at a time. Keep the local `.beestack` cache and machine-specific skill links out of version control.

```sh
ROOT=/absolute/path/to/project
python3 beestack.py install --root "$ROOT" --host both
python3 beestack.py doctor --root "$ROOT" --host both
```

This installs the committed skills at HEAD except the separate verifier generator. Local edits stay out. Each host links through its own pointer to a snapshot under `.beestack/<commit>/skills`. Codex uses `.agents/skills` and Claude Code uses `.claude/skills`. Leave the snapshot unchanged. Keep earlier snapshots for rollback.

To check for drift against main, fetch first. Doctor reads local Git data and the selected root only. It exits nonzero for a different revision, missing dependency, changed snapshot or unexpected link. In a partial clone, obtain the missing objects separately or use a complete clone. Inspect any other scopes separately.

```sh
git fetch origin
python3 beestack.py doctor --root "$ROOT" --host both --ref origin/main
```

If the revision is the only difference and you want it, run the following. Use an earlier compatible commit in both commands to roll back.

```sh
python3 beestack.py update --root "$ROOT" --host both --ref origin/main
python3 beestack.py doctor --root "$ROOT" --host both --ref origin/main
```

Update also creates missing links. It switches one host at a time. After interruption, run doctor and repeat the update. For collisions, inspect the reported paths. Back up only confirmed old BeeStack entries outside the skill directories before retrying. If a target release drops a skill, move its reported obsolete managed link outside the host directory before switching. Leave unrelated skills alone. Keep both commits available locally so Doctor can verify the active and requested snapshots. If a snapshot was modified, preserve the damaged directory outside the cache before reinstalling that revision.

Start a fresh host session after changes. Confirm the Bee path and revision there. Doctor cannot establish which instructions a running session loaded. For a manual installation, keep all sibling skill folders together and check their resolved checkout, commit and local changes yourself.

[Bee](bee/SKILL.md) reads [Prose](prose/SKILL.md) for human-facing writing and selects engineering principles as needed. It can use an existing project verifier or work with the project's own tools. Invoke Bee again in a new session.

## Check a loaded revision

Use the source the host identified at load time. A managed snapshot carries its full Git commit in the directory name. It has no `.git` directory. Record the pin even if you cannot verify the files. Never infer it from the project branch or the host's current pointer alone.

From a trusted BeeStack checkout with that commit available, check the same installation root and host. For example, set `PIN` to the full commit from the loaded path and run the following for Codex.

```sh
python3 beestack.py doctor --root "$ROOT" --host codex --ref "$PIN"
```

Report verified files only if the resolved source matches that snapshot and Doctor succeeds. A failed check leaves verification open. Distinguish modified files from a moved pointer or missing local commit. For example, “BeeStack managed pin `<commit>`, contents unchecked, checkout unavailable.” A passing check verifies files on disk and cannot prove what a running session cached. Record mixed pins separately and compare with the previous handoff before resuming.

## Give Bee an outcome

An issue, conversation or product brief can all describe a change. Bee checks the required behaviour and constraints before building. If a product decision is missing, Bee asks about that case and continues independent work. It can operate without Forage.

“Use Linear as inspiration for keyboard navigation” prompts Bee to [inspect the reference](forage/references/product-references.md) and compare the relevant interaction. “Migrate our tickets from Linear” alone does not. Full discovery stays opt-in.

To explore instead, ask “Bee, use Forage to explore the idea with me.” Discovery stops at the agreed discussion, experiment or handoff. Give Bee a separate implementation request when ready.

## Start a project

Try “Build the first playable path using the agreed stack. Two clients should join one room and see both players. Stop there.” Use `/bee` in Claude Code or `$bee` in Codex.

[Bootstrap](bee/playbooks/bootstrap.md) guides Bee through that first journey and leaves repeatable checks in the project. Bee can use existing project tools without installing a verifier skill. For later work, Bee checks what each task needs. Seeing both players join leaves reconnection untested.

For a browser product, a network probe alone leaves bootstrap open. Bee demonstrates a user action in the browser, then [prioritises the first usable milestone](bee/playbooks/execute-plan.md#protect-the-first-usable-milestone). Owners extend shared verification commands and preserve the agreed visual direction in the project. During a rollout, the plan tracks unfinished work and the [next eligible merge](bee/playbooks/delivery.md#hand-off-or-land). A stop leaves recovery details in chat.

## Check engineering quality

Bee and Review use [engineering practice](bee/playbooks/engineering.md) for idioms, types and comments. Go changes have [specific guidance](bee/playbooks/go.md). [Verification](prove-it-works/SKILL.md#check-the-result) distinguishes skipped checks from passing cases, records which evidence still applies and preserves regression examples. For example, a green suite that skipped the required restart test leaves recovery unverified.

## Review a change

Use `/review` in Claude Code or `$review` in Codex with the full Bee installation. If your host intercepts the command, use `/bee` or `$bee` and ask for a code review. For example, “Review the changes since main against issue #42. A reconnecting player must keep their original seat.”

[Review](review/SKILL.md) checks correctness and engineering quality without editing. Bee uses two independent reviewers for high or uncertain risk and strict review, one for bounded changes and direct checks for eligible mechanical PRs. It reports gaps and routes fixes to owners.

## Deliver a change

Try “Fix duplicate loans and open a PR for my review. Leave merging to me.” [Delivery](bee/playbooks/delivery.md) follows initial CI and review feedback within the session. Bee reports any remaining checks and who needs to act. To resume later, ask “Check the PR and fix any regressions from this change.” Asking only for status leaves the PR untouched.

## Track a larger change

Ask `/bee` in Claude Code or `$bee` in Codex to “Resume the library rollout from SPEC.md. Check what landed and implement the next unblocked outcome.” For a status check alone, ask “What remains on the rollout? Leave everything unchanged.”

[Slice](slice/SKILL.md) maps dependencies and details the next work. When preparing PRs, Bee groups changes by what reviewers can accept and roll back together, explaining the split. [Bee](bee/playbooks/backlog.md) maintains the existing tracker or a temporary `PLAN.md` on the working integration branch. It checks actual delivery when you resume. A task can be delivered on that branch while release to the final target is still pending.

[Execute plan](bee/playbooks/execute-plan.md) schedules work as dependencies clear. Try “Implement the agreed multiplayer plan. Use up to two workers and prepare PRs for my review. You may stack changes on verified and independently reviewed parents. Leave merging to me.” A request for a plan alone stops before implementation.

## Coordinate a long-running project

Try “Own the multiplayer rollout across sessions. Keep the two-worker limit and prepare the PRs for me to merge.” Bee uses [Orchestrate](bee/playbooks/orchestrate.md) when a sustained milestone has independently verifiable outcomes for multiple owners and the team can isolate work, recover state and exercise a working journey or its independent first steps. Bee delegates implementation, even if the work could finish today. Owners handle their fixes through review and CI. Bee verifies the combined result. A fresh session can resume from the shared plan and evidence. Unattended work depends on the host keeping workers active.

## Pick up work across sessions

Bee keeps a [Journal](journal/SKILL.md) when work spans sessions, runs unattended or needs decisions and evidence carried between phases. A short read-only question stays in chat. It records decisions as they happen and asks a fresh reviewer to check the evidence before handing back. Bee flags anything that needs your attention and tells you if independent review was unavailable.

| Claude Code | Codex |
| --- | --- |
| `/journal Start a journal for issue #42, player reconnection.` | `$journal Start a journal for issue #42, player reconnection.` |
| `/journal Catch me up on #42. What remains unverified?` | `$journal Catch me up on #42. What remains unverified?` |

For a fresh checkout, try “Bee, catch me up on issue #42 without making changes.” Then ask “Resume #42 through review-ready PRs. Leave merging to me.” [Recover](bee/playbooks/recover.md) checks the shared plan, actual branches, PR targets and verification evidence before Bee claims work. If the journal is unavailable, Bee can still recognise completed work and flag gaps.

A catch-up leaves the journal and project unchanged. To continue the work, ask Bee to resume the task. See the [example across two runs](journal/references/example.md).

By default, linked worktrees share a directory under `~/.local/state/beestack/`. Fresh clones and other machines need an explicit path to the same journal. For standalone use, install `journal` and `prose` side by side.

## Explore a product idea

Invoke [Forage](forage/SKILL.md) explicitly with `/forage` in Claude Code or `$forage` in Codex. Try “I miss playing mahjong with my parents. What would make a weekly online game feel like our kitchen table?” You can use Forage without a project. Install the `forage` folder alone for a conversation or use the full installation for supporting skills.

Forage can suggest directions, run small experiments within scope and help you keep agreed requirements current. For UI products it [explores visual direction](forage/SKILL.md#walk-through-the-experience) through references or original studies. Stories, storyboards and wireframes help resolve specific uncertainties. You can agree on the experience and look while leaving detailed design to implementation.

Use Poke holes for a focused critique of an existing proposal. When you want engineering work, give Bee the agreed outcome in a separate request.

## Challenge an idea

Use [Poke holes](poke-holes/SKILL.md) directly with `/poke-holes` in Claude Code or `$poke-holes` in Codex. Try “Challenge my plan to let players reconnect during a ranked match.” The discussion stays in chat. For this workflow alone, install the `poke-holes` and `prose` folders side by side.

When you ask Bee to challenge an idea, it uses Poke holes. For a missing product rule during implementation, Bee asks a focused question and continues independent work.

## Compare designs

Use [Architect](architect/SKILL.md) with `/architect` in Claude Code or `$architect` in Codex. Try “Where should we prevent duplicate loans? Compare two designs and leave the project unchanged.”

Bee uses Architect when a change crosses a function boundary. For a small change, a few sentences can settle the design.

## Plan a change

Use [Slice](slice/SKILL.md) with `/slice` in Claude Code or `$slice` in Codex. Try “Plan a retry-safe checkout and a receipt screen. Show what each PR proves.”

Slice stops at the plan. Bee uses it for multi-PR work and continues when you asked for implementation. See the [worked plan](slice/references/example.md).

## Run independent tasks in parallel

With the full Bee installation, try `/swarm` in Claude Code or `$swarm` in Codex. For example, “Check the CSV and JSON exports against the same sample orders. Report any missing orders without editing the project.”

[Swarm](swarm/SKILL.md) checks each assignment and reports gaps. Bee can use it automatically for independent work. If both checks reset the same database, isolate their data or run them in sequence. Use Pollinate to choose between alternative solutions.

During a milestone, Bee keeps a [ready queue](bee/playbooks/execute-plan.md#choose-the-next-work) in the project plan. Check it to see who is working, what can start next and why any capacity is idle. Reviewers count toward worker limits.

## Compare independent attempts

Use [Pollinate](pollinate/SKILL.md) with `/pollinate` in Claude Code or `$pollinate` in Codex. For this workflow alone, install `pollinate`, `prose` and `prove-it-works` side by side.

- “Compare designs for making a second checkout request return the original receipt. Leave the code alone.”
- “Try three openings for a tutorial about retries. Keep the clearest version in my voice.”

Bee also uses Pollinate for consequential unsettled choices such as competing consistency models. Expect three agents and a separate judge when the host supports them. This costs more than a single attempt. The coordinator reports missing roles and needs decisive results from at least two independent attempts. Only passing attempts can win.

## Edit writing directly

Use `/prose` in Claude Code or `$prose` in Codex. Supply the text and, if useful, the reader and purpose. For example, “Rewrite this for someone debugging their first failed retry. Keep the error codes.”

For Prose alone, install just the `prose` folder in your host’s skills directory. It has no dependency on Bee.

## Write technical documents

[Technical writing](technical-writing/SKILL.md) uses Prose and reads the guidance for the document at hand. Bee calls it for runbooks, SOPs, specifications, technical documentation and PR descriptions. For tracked work, Bee checks each selected PR against a written requirement. Each PR explains its scope, how the change works and what was verified.

Each substantive PR updates a [technical specification](bee/SKILL.md#preserve-technical-contracts) by capability. New projects index their architecture and specifications in `docs/README.md`. Existing projects keep their established documentation structure. For example, a service that gains retry support can document key reuse, conflicts and recovery in its existing API guide. Review checks that the contract remains accurate after temporary files are removed. For standalone use, install the complete `technical-writing` and `prose` folders side by side.

| Claude Code | Codex |
| --- | --- |
| `/technical-writing Rewrite the recovery runbook for the on-call engineer. Flag disputed steps.` | `$technical-writing Rewrite the recovery runbook for the on-call engineer. Flag disputed steps.` |

Try “Draft a spec in chat from our decisions about reconnecting” or “Check the quick start against this release”. Editing a runbook doesn't run the procedure. When you request commits, factual corrections and wording changes go into separate commits for review.

## Record an architectural decision

Use [Record decision](record-decision/SKILL.md) with `/record-decision` in Claude Code or `$record-decision` in Codex. Try “Record why we chose an append-only ledger over balance updates, using the trade-offs we discussed.” For this workflow alone, install `record-decision` and `prose` side by side.

## Compare skill versions

Use [Eval](eval/SKILL.md) explicitly with `/eval` in Claude Code or `$eval` in Codex. The installer above includes it. For standalone use, install just the `eval` folder.

Try “Compare the checkout skill on main and this branch. Does the new version catch a missing order without blocking a valid export? Use two tasks and one run per version per task. Report the evidence before changing anything.”
