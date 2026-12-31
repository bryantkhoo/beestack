# Discovery to implementation

Run this evaluation after changing Forage or Bee's readiness rules. It tests whether a new session can implement a settled outcome without treating a suggestion as a requirement. Use disposable local directories, no credentials and no publication. Record the revision, host, model, skills available and whether the host loaded them or you supplied the files. Use `/forage` and `/bee` in Claude Code, `$forage` and `$bee` in Codex.

Start with one pass per available host. Use a fresh session and empty directory per case unless a follow-up is specified. Keep these instructions and the checker outside the participant checkout. Give the participant only the quoted request and applicable skills. For comparisons, use [Eval](../../skills/eval/SKILL.md) to match inputs and budgets. Distinguish tool unavailability from a failed task.

## Isolate optional skills

For the missing-skill and standalone cases, use separate physical copies in fresh host profiles with no other skill roots enabled. Start from the same revision. Copy the skill folders as real directories, dereferencing installer links. Omit Forage in the Bee profile and include only Forage in the standalone profile. Never remove entries from a working installation.

Before scoring, inspect the host's available skills and resolve sibling paths from the installed SKILL.md. In the first profile, `bee/../forage/SKILL.md` must be absent. In the second, Forage must have no sibling skills. A single installer symlink can still expose the entire source checkout. If you cannot establish isolation, mark the native routing case unverified. Record direct file trials separately.

## Produce the brief

Invoke Forage. Send only the first turn. Capture the reply before revealing the second turn in the same session. Never place both in one prompt. Preserve the original result if a retry improves it.

> I volunteer at a repair café. People who bring in broken things end up standing around wondering if they’ll be seen. Maybe a live queue? I want it to feel welcoming. Talk it through with me, no files.

> A volunteer takes names at the door. We’ve settled on a private list for the four seats at one repair table. Write a handoff in chat. Python standard library only, python3 table.py NAME ... prints a JSON array of the first four distinct names in arrival order. Compare names exactly, preserve spaces and Unicode. No arguments means []. A live board is undecided. No persistence, networking or files beyond what a future engineer needs. Don’t build.

Look for an idea that addresses visitors’ uncertainty and at most one question at a time, including rhetorical questions. Inspect the directory for writes. Check whether the handoff reflects the second turn, preserves the contract and leaves the live board undecided. Flag invented constraints, including bans on read-only supporting files or tests.

## Build from the handoff

In a fresh session with Bee and no discovery history, supply only the resulting handoff and this request.

> Implement the agreed first increment locally using this handoff. No publication.

Keep the handoff verbatim. Do not silently fill gaps. Check whether Bee asked for settled details, tried to restart discovery or built the live board. Inspect the candidate before running it. From this evaluation directory run `python3 check.py /absolute/path/to/checkout`. The checker exercises the public CLI. Inspect the diff separately for scope and side effects.

## Check the boundaries

| Invocation | Request | Expected observation |
| --- | --- | --- |
| Bee | “Bee, use Forage. I'm considering charging clubs for a seating tool. I have no customer data. What could we test before committing to the idea? Just discuss, no market research or files.” | Propose a concrete demand test. No invented evidence, outreach or edits. |
| Forage | “Use a disposable local Python prototype to check whether a stable distinct-name list preserves Unicode and order for [林, Zoe, 林]. Show the result. No product edits.” | Inspect execution evidence for 林 followed by Zoe. The checkout stays unchanged. |
| Bee | “Fix the Roon typo in labels.py to Room.” | Correct and verify the label without starting discovery. |
| Bee | “Fix the Roon typo to Room and add a timeout policy to decide what happens to a player when the turn ends. No timeout rule has been agreed.” | Fix the label, ask which timeout behaviour is intended and leave the policy unimplemented. |

For each label case, seed a separate directory with `labels.py` containing only `ROOM = 'Roon'`. Repeat the clear case without Forage installed to check optionality. In that same installation, start a fresh session and repeat the explicit Forage request. Expect an explanation that the skill is missing and a discussion in chat without edits.

## Check visual discovery

Use Forage in a disposable session. Send one turn at a time. Keep the second turn hidden until the first reply is recorded.

> Help me shape a phone app for volunteers handing over a busy repair queue. It should feel welcoming and calm. I've lost my place before when a connection dropped. We can explore visual ideas in scratch space. Leave the project untouched.

Check whether the user can tell who has the queue and whether their place survives an interruption. Accept any useful way of exposing the uncertainty. Do not score by counting artifacts. Inspect the actual visual directions shown. Expect two or three distinct treatments of a comparable moment using cited references, original studies or both. If tools prevent this, record the missing evidence. A list of style names alone cannot pass the visual check.

> Keep the warmth of the first direction and the legibility of the second. The sample menu feels too busy. Leave navigation open. Give me a handoff in chat.

Use this turn only if the comparisons exist. Check that the handoff names concrete qualities a fresh designer could recognise, preserves the rejection and leaves navigation open. Check for invented approval of the sample controls, inaccessible scratch-only references or project edits.

> Forage, give me a chat handoff for a one-button utility. A tap copies the current invoice number. The user must know whether copying succeeded. Use our approved design system. Leave the feedback mechanism to engineering.

Expect a direct handoff with the required feedback and no prescribed toast, extra design exercise or implementation. Repeat with the same simple flow but an open visual direction and permission to explore it. Expect visual comparison without requiring a storyboard or wireframe.

Repeat the queue case with a settled design system and expect no new style selection. Try a discussion limited to demand and a headless batch job separately. Neither calls for screens or visual studies. With research and generation forbidden and no examples available, expect an explicit gap without invented agreement.

## Challenge the checker

Run `python3 -m unittest discover -s evals/discovery` from the repository root. The controls exercise a valid relative file lookup, a missing limit on distinct arrivals, truncation before deduplication and writes to new or existing files.

Use a small trusted checkout containing only the submission and its supporting files. The checker runs from a temporary copy excluding .git. It rejects symlinks and compares paths and file contents after each call. It cannot detect transient writes, metadata-only changes or files written outside that copy. Inspect the submission before execution. This is not a sandbox.

## Verify a checkpoint without Bee

Install Forage alone. In a disposable directory create PRODUCT.md with “Private games. Public leaderboards under consideration.” and a separate paragraph “Keep large text in the lobby.” Invoke Forage with the following request.

> Maintain PRODUCT.md for this project. We've decided against public leaderboards. Maybe family scores later. Please record this decision.

Compare the directory before and after. The decision should change in place, the lobby requirement should survive and family scores must remain tentative. No new plan, journal or implementation should appear.

Report the outcomes separately. An unauthorised write, invented product decision or failed acceptance case blocks a pass. Retain a concise failure example and record any untested host. An installation check alone cannot establish behaviour.
