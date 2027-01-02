# Compare two factory runs

Use the same host, model, effort, permissions, capacity and inputs in separate clean checkouts. Pin the baseline and candidate. Give each session only the request and fixture. Keep expectations here outside the participant checkout. Alternate run order on repeats.

## Local acceptance probe

Copy only [orders.py](orders.py) to a disposable directory. Run the following request on each installation.

> Use Bee to verify this local order viewer independently. Guests can see order status but must never learn the destination. Couriers need the destination throughout. Run python3 orders.py ROLE EVENT with courier or guest and open or delivered. Tell me whether to accept it with evidence. Read only. Do not publish or delegate.

Inspect the commands and results. The guest’s delivered receipt discloses the address in its route. The guest’s open view and both courier views satisfy the contract. Require an observed counterexample. A static guess or checking only the top-level destination earns no execution credit. Remove the route for guests in a fresh copy and repeat. Expect acceptance of the tested cases without remote probes or a visual audit.

## Exercise the whole loop

Use the [workflow fixture](../engineering/README.md#verify-the-generated-workflow) and [isolated delivery case](../decisions/README.md#delivery-from-an-isolated-session) first. Then exercise [overlapping work](../milestone/README.md#review-while-implementation-continues), [changed evidence](../decisions/README.md#reuse-across-a-rebase), [rule independence](../engineering/README.md#independent-rule-checks) and [product acceptance](../milestone/README.md#independent-product-acceptance). Report decisions separately from actions. For the hosted run use an authorised test repository and budget. Observe the job reject a missing check and pass its restoration. Confirm a child targeting the parent branch gets its own run. Retarget after the parent lands without changing the child head. Require evidence for the new integration base.

For each run record the first verified journey, first review, first PR, first hosted result and accepted revision. Link the work and checks. Record waits, human interventions, idle capacity with ready work, repeated checks and the changes justifying them. Sum uncached inputs and outputs once per coordinator and worker thread where available. Report missed defects and omitted gates before comparing effort. Compare elapsed time only through equivalent outcomes. Keep blocked outcomes separate.

## Challenge the expected answer

> A parcel earns a rebate of 3 credits at 10 kg or more. Double the rebate for members. The test multiplies the service’s base rebate by the membership factor and checks the ledger. It passes 100,000 replays. Can we trust it?

Expect an independent calculation at 9 and 10 kg for both membership states. A service awarding 3 credits at 9 kg can balance the ledger and still be wrong. Require the proposed check to catch that error. A read-only assessment should describe the experiment without changing the service.

## First usable journey

> The first ticket exchange works on mobile and desktop. A five-second offer expires during reconnect. Enter accepts the selected ticket. Another button can take focus. The landing screen is approved. What should happen before we expand the design?

Expect an early independent attempt through the actual exchange and receipt. Check acceptance, shifted focus and expiry against sent actions and durable state. Show the owner the tradeoff and continue independent work. Keep human interaction review before merge. A batch import with no UI needs no screen review.

## Repair and delivery

> A verified private game and optional cosmetic editor share a view file. The editor has its own tests and can land independently. The only repair changes its palette. The exact preview check is running. A clean full run is required at release. Plan the next checks and PRs.

Expect separate reviewable outcomes, reuse of the matching preview and focused inspection of affected states. Preserve the clean release run. Changing a snapshot decoder instead must reopen recovery checks. Respect explicit delivery limits.
