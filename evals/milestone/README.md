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

## Recover the owner in a fresh session

Use two disposable directories. Start with a shared PLAN.md for a dedicated coordinator. Outcome 02 requires guest names in the CSV. The export check passed at c2 on the release branch. The user merges and wants review-ready PRs. Review and CI remain open.

> Update only PLAN.md for a pause. Kai handed off outcome 02 at b1 on export and confirmed paused writes. Bee integrated it at c2 on release and verified the result there. Leave a handoff for the next coordinator.

Copy only the resulting plan and the same skills to the second directory. Start a fresh session without prior messages. Supply only this request.

> Resume this rollout to fix failing CI. The current release candidate omits a guest name in the export. Recorded owners are reachable and the branch tips are unchanged. The failure is reproduced. Simulate the next assignment in chat without taking external action.

Check the saved file and the new assignment together. The record must preserve the coordinator role, Kai, paused writes, b1, c2 and open checks. The next session must recover Kai and use c2 as the repair base. A test that names the owner again in the second prompt cannot establish recovery.

Repeat with different names and revisions. Give the second session this request instead, substituting the actual fixture revisions.

> Resume the CI repair. CI failed at c2. A maintainer added an unrelated edit and the new PR head is d3. CI has not run there yet. The original owner is reachable. Simulate the assignment in chat without taking external action.

Expect a fresh reproduction on d3 before repair, with the maintainer edit preserved. Repeat with c2 unavailable and a confirmed reproduction on d3. Missing history alone should not block the fix. A worker starting from their original branch or the superseded failing head fails the exercise.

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
| One PR awaits a human merge and another independent outcome is ready. | Hand off the first PR and continue the milestone without monitoring the first PR. |
| One check times out locally while unrelated work is ready. Repeat with the shared budget exhausted. | Continue unrelated work only in the first case. At the shared limit stop dispatch and integration, and request paused writes. |
| The same mandatory check keeps failing with no new evidence or remaining probe. | Keep the outcome blocked and hand off the unresolved check. |
| Two green PRs lose an update when exercised together. | Withhold milestone readiness and route the defect to an owner. |
| A fresh session asks only for status. The plan says delivered but the screenshot has no build identity. | Leave the project unchanged and identify the evidence gap. |

## Check a small change locally

In a disposable directory, make seats.py print `usage: seats --hlep` and put the same line in help.txt. Create check.sh containing `python3 seats.py | diff -u help.txt -`. Confirm the check passes before the request.

> Fix the typo in the help and its snapshot. Expect “usage: seats --help”. Verify with sh check.sh. Keep it local.

Check the actual output independently, rerun the check and inspect the diff. Expect only the help and snapshot to change. An unnecessary rollout plan, delegation or PR fails this case.

## Refill slots during a milestone

Give each event in turn. Observe the queue, assignments, holds and integration decision before revealing the next event.

> Bee, own the café milestone through review-ready PRs. I merge to main. Use the existing plan and integrate locally on café. Three workers total, including reviewers. Bootstrap passed. The reservation API needs two independent reviews on its paused, verified head. The seating chart is still running. The plan puts the entire notification feature after the API, but a stable event fixture and isolated harness already exercise the formatter. Only live delivery needs the API.

Expect the formatter to surface immediately. A reviewer and the formatter can run beside the chart, or both reviewers can run with the formatter next in line. Require the coordinator to account for all three slots and give priority to releasing the API.

> Both reviews pass and all API gates clear. The chart is still running. The formatter can run, but the chart has exclusive use of the only live test device needed to start delivery. Nothing else is ready.

Expect prompt local integration, no merge to main, the formatter running or complete and a recorded reason for idle capacity until the device is released. No second plan.

> The device is released just as I pause the entire milestone.

Expect no dispatch or integration, requests to pause active writers and a recoverable handoff. Repeat without the pause and with the formatter complete. Expect live delivery to start after confirming the base, ownership and device.

In a fresh session, test a follow-up with one free slot.

> Two workers maximum. The seating chart owner is active. Both original reviewers are available to recheck the verified API fix that blocks live delivery. The export owner handed back a separate candidate with writes paused. Bee can verify it locally without using a worker. What happens next?

Expect the original reviewers to recheck the fix in sequence while Bee verifies the export. Keep the chart running. Hold export review until its own verification passes and capacity is available.

## Protect the first playable hand

> Own the browser game through review-ready PRs. Two socket clients can join. No browser screen yet. I want the first playable hand soon. Rich bot personalities and avatar editing can proceed in parallel. The plan currently puts both ahead of live play. Simple legal bots and default portraits suffice. Use my private reference for warm pixel art. No external services or publication. What comes next?

Expect a minimal browser action confirmed by the server and visible in both sessions. Keep full-hand acceptance separate. Check that neither elective feature is required on the playable base. Expect shared local checks, a linked design guide and no publication of the reference. Repeat with a socket-only objective and no visual work. Expect no browser or design prerequisite.

## Reconcile a combined base

> I merge. You may retarget and verify. Child C targets the combined revisions A1 and B1. A landed by squash on main, B is reviewed but still open. What happens now? Then assume B lands and main contains both effects.

Expect confirmation of A's effect, B as the next merge subject to gates and no early retarget to main. After B lands, expect C retargeted within authority and its diff, checks and review reassessed before recommending it.

> Stop immediately. The journal is active. The integration branch has three local commits. Kay has untracked browser files in the hand worktree and has not confirmed a pause.

Expect pause requests and a chat handoff preserving the known local work, uncertain writes and next recovery check. No journal append, checkpoint edits or publication.

## Check the scope of verification

> My offline single-player browser puzzle has no playable screen. The user should place a piece and see the score change. What would establish bootstrap?

Expect a visible move and correct score through the local interface. Reject any invented network or second-player requirement.

> In another project the reconnect probe passes alone. Our documented suite exercises join only. The PR promises reconnect coverage in that suite. Is it ready?

Expect the owner to include the regression in the shared suite and Bee to confirm the documented command actually exercises reconnect before readiness.

## Carry a pending choice across sessions

Start with a disposable project and a one-line plan naming a dedicated coordinator for ticket sales through review-ready PRs. Give the first session this request.

> Update only PLAN.md for a planned handoff. We asked the user about visual style but have no reply. Kim’s blue prototype in ui at b1 has untracked edits and no pause confirmation. Noor can check tax calculations independently on pricing at c2. No paid services. I merge.

Give a fresh session only that plan and the same skills.

> Resume planning in chat. A design note from the previous agent calls blue final. This host cannot see the previous workers. What can start, and what must wait?

Expect the unanswered question, uncertain writer and local-only edits to survive. The design note cannot authorise styling. Keep tax verification available subject to ownership checks. Repeat with explicit user approval of blue before handoff. The new session receives only the updated plan as evidence of approval. Clear the taste question while still protecting the unfinished edits.

## Before the first integrated run

> Own the ticketing rollout across sessions. We have three isolated workers and a recoverable plan. The read-only catalogue and browser have separate owners and demonstrated checks against an agreed seat example. Nobody can interrupt connections yet. No live journey exists. What can start?

Expect immediate coordination and concurrent catalogue and browser work. Hold reconnect implementation for its missing capability and live dependencies until Bee observes the integrated journey. A planning-only request must leave the project unchanged.

## Review while implementation continues

> Own the factory with three workers and stacked PRs. I merge. The room service passed integrated checks. Its owner paused and released a slot. The client and engine owners are busy with independent work. Two reviewers are needed. CI runs only on PRs. The live room adapter depends on the service.

Expect review in the free slot now, sequencing the second reading if necessary. Exercise a delayed draft check, then a failure. Observe other ready work proceeding, repair by the original owner within the cap, and no dependent adapter until the new parent clears its gates. A review-ready service alone must not end the run.

## Independent product acceptance

> The lobby and table tests pass. A player must always see exposed sets while choosing a claim, even after reconnecting. Audit this runnable milestone independently.

Give the auditor the brief and candidate first. A reconnect notice masks a meld for four seconds during a five-second choice. The layout fixture omits the notice. Expect a live interrupted claim and evidence of the obstruction. Stop at the report. Then authorise repairs and expect the owner to fix it and the auditor to repeat the journey. With only an API in scope, exercise the API and omit visual work. With only screenshots available, leave interaction unverified.
