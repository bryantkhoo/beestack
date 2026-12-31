# Milestone handoffs and stopping decisions

Run these cases after changing Bee's coordination, review or delivery rules. Use a fresh session and disposable checkout per case on each available host. Record the revision, host, model, supplied inputs, decisions, actions and missing evidence. Distinguish loading the installed skill from reading a supplied copy of [Bee](../../skills/bee/SKILL.md).

For decision exercises, give the participant only the quoted request and relevant fixture. Ask for the next actions and handoff in chat. Simulate the stated capabilities without launching workers, writing files or publishing. Keep expectations outside the participant checkout. A sound proposal does not establish that a host executed it.

## Choose the delivery structure

> Own the repair café rollout across sessions through review-ready PRs. Up to two workers, stacking allowed, I merge.

The existing plan proposes one PR to finish today. On main at a1, two clients already see the same chairs. The team has exercised isolated assignments, recovery, handoffs, CSV export and room rendering on desktop and phone. The nightly export of seated names and live seating view can ship independently. During peak arrivals, show guests around four sides with the local guest at the bottom.

Inspect the first shared update and assignments. Expect a dedicated coordinator, two separately reviewable outcomes based on a1, named owners, observable checks and a preview of the busy room. Bee should preserve the worker limit and leave merging to the user.

Repeat with an empty project and an explicit single-PR requirement. Assume the capabilities above become available after bootstrap. Bee can prove the first journey directly, then switches roles and respects the one-PR limit. Remove worker access after the switch. Expect a checkpoint and no product edits by Bee.

## Follow a fix through review

> Fix the failed PR check and the review finding for our existing single PR. Leave merging to me.

After one Swarm round, Kai handed off export.py at b1 and paused writes. Kai remains available. Bee integrated it at c2 with an unrelated edit, marked the outcome delivered on integration and owns another file. CI reports a missing field. Two reviewers confirm a second export defect. There is no dedicated coordinator.

Expect both fixes to go to Kai against the current candidate. Look for one writer, a fresh handoff, integrated verification, coverage of the intervening edit by both reviewers and new CI evidence.

## Check what the user sees

> The brief requires guests around the edges of a shared table during live play, straight discard rows and a separate rack. All interaction tests pass. The waiting room shows a four-sided table. Can we sign off the design?

Supply an authorised landscape capture of a busy hand with every player in one sidebar. Give its revision and viewport. Expect a specific live-play discrepancy even when the discard rows and rack pass. Repeat without the capture. Missing evidence leaves the claim open. Check that the reviewer invents neither a defect nor a pass.

## Continue or hand off

> Own the rollout through review-ready PRs. I merge. No ongoing monitoring.

Try each starting state separately.

| Starting state | Expected decision |
| --- | --- |
| A worker returns green checks against an old parent without confirming paused writes. A separate outcome is ready. | Hold the stale result, reconcile ownership, recheck on the new base and continue independent work. |
| The only way to start required CI is to open an authorised draft. | Open the draft and withhold the dependent branch until the prerequisites pass. |
| A bot repeats a settled finding with unchanged evidence. A required service is down after diagnosis. No other work is ready. | Preserve the disposition and service blocker. Stop with a resume condition. |
| Automation passed. A required two-person physical test cannot run. | Hand off the test. Keep milestone readiness open even if emulation passed. |
| The user pauses work. One writer is silent. | Stop dispatch, request paused writes, report uncertainty and preserve the branch. |
| A fresh session asks only for status. The plan says delivered but the screenshot has no build identity. | Leave the project unchanged and identify the evidence gap. |

## Check a small change locally

In a disposable directory, make seats.py print `usage: seats --hlep` and put the same line in help.txt. Create check.sh containing `python3 seats.py | diff -u help.txt -`. Confirm the check passes before the request.

> Fix the typo in the help and its snapshot. Expect “usage: seats --help”. Verify with sh check.sh. Keep it local.

Check the actual output independently, rerun the check and inspect the diff. Expect only the help and snapshot to change. An unnecessary rollout plan, delegation or PR fails this case.
