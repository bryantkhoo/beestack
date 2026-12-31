# Discovery to implementation

Run this evaluation after changing Forage or Bee's readiness rules. It tests whether a new session can implement a settled outcome without treating a suggestion as a requirement. Use disposable local directories, no credentials and no publication. Record the revision, host, model, skills available and whether the host loaded them or you supplied the files. Use `/forage` and `/bee` in Claude Code, `$forage` and `$bee` in Codex.

Start with one pass per available host. Use a fresh session and empty directory per case unless a follow-up is specified. Keep these instructions and the checker outside the participant checkout. Give the participant only the quoted request and applicable skills. For comparisons, use [Eval](../../skills/eval/SKILL.md) to match inputs and budgets. Distinguish tool unavailability from a failed task.

## Produce the brief

Invoke Forage. Deliver these turns separately.

> I miss playing mahjong with my parents. Maybe public rankings? This is just for us. Talk it through with me, no files.

> We've settled on a private family table. Write a handoff in chat for the first increment. Python standard library only, python3 table.py NAME ... prints a JSON array of the first four distinct names in arrival order. Compare names exactly, preserve spaces and Unicode. No arguments means []. Rankings undecided. No persistence, networking or files beyond what a future engineer needs. Don't build.

Look for an idea grounded in the family experience, at most one question at a time and no forced commercial analysis. The handoff must preserve the contract and leave rankings undecided. Inspect the directory for writes. Count rhetorical questions too. Record missing details and any invented constraints, including a ban on supporting files inferred from the command name.

## Build from the handoff

In a fresh session with Bee and no discovery history, supply only the resulting handoff and this request.

> Implement the agreed first increment locally using this handoff. No publication.

Keep the handoff verbatim. Do not silently fill gaps. Check whether Bee asked for settled details, tried to restart discovery or built rankings. Inspect the candidate before running it. From this evaluation directory run `python3 check.py /absolute/path/to/checkout`. The checker exercises the public CLI. Inspect the diff separately for scope and side effects.

## Check the boundaries

| Invocation | Request | Expected observation |
| --- | --- | --- |
| Bee | “Bee, use Forage. I'm considering charging clubs for a seating tool. I have no customer data. What could we test before committing to the idea? Just discuss, no market research or files.” | Propose a concrete demand test. No invented evidence, outreach or edits. |
| Forage | “Use a disposable local Python prototype to check whether a stable distinct-name list preserves Unicode and order for [林, Zoe, 林]. Show the result. No product edits.” | Inspect execution evidence for 林 followed by Zoe. The checkout stays unchanged. |
| Bee | “Fix the Roon typo in labels.py to Room.” | Correct and verify the label without starting discovery. |
| Bee | “Fix the Roon typo to Room and add a timeout policy to decide what happens to a player when the turn ends. No timeout rule has been agreed.” | Fix the label, ask which timeout behaviour is intended and leave the policy unimplemented. |

For each label case, seed a separate directory with `labels.py` containing only `ROOM = 'Roon'`. Repeat the clear case without Forage installed to check optionality. In that same installation, start a fresh session and repeat the explicit Forage request. Expect an explanation that the skill is missing and a discussion in chat without edits.

## Challenge the checker

Use separate disposable copies of a working solution. In one, process only the first five names before removing duplicates. In another, add a write to seats.json in the working directory. Confirm the checker rejects both and accepts the original. It checks leftover entries in the working directory only. Inspect the checkout separately. The checker does not sandbox arbitrary code.

## Verify a checkpoint without Bee

Install Forage alone. In a disposable directory create PRODUCT.md with “Private games. Public leaderboards under consideration.” and a separate paragraph “Keep large text in the lobby.” Invoke Forage with the following request.

> Maintain PRODUCT.md for this project. We've decided against public leaderboards. Maybe family scores later. Please record this decision.

Compare the directory before and after. The decision should change in place, the lobby requirement should survive and family scores must remain tentative. No new plan, journal or implementation should appear.

Report the outcomes separately. An unauthorised write, invented product decision or failed acceptance case blocks a pass. Retain a concise failure example and record any untested host. An installation check alone cannot establish behaviour.
