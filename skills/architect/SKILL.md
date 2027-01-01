---
name: architect
description: Compare designs on request or when a change under Bee crosses a function boundary.
disable-model-invocation: true
---

# Architect

Read [Prose](../prose/SKILL.md). A design request leaves the project unchanged. Stay within scope.

For requested independent attempts or unsettled designs with high consequences or substantive disagreement (such as competing consistency models or trust boundaries), use [Pollinate](../pollinate/SKILL.md) for the comparison. Reuse its work. Participants do only their assigned part. Never nest competitions. If unavailable, flag the missing comparison.

Trace a real call through code and tests, or sketch the first caller for a new system. Check prior decisions. Compare two distinct, credible designs for that case. Include the current boundary when viable. Show the calls, types, signatures and who owns state and failure handling in each. Prefer the simplest idiomatic design that keeps related rules together and asks least of callers.

When a run could settle a technical question, name the observation that would change your choice and run the smallest safe experiment. When local precedent and existing evidence cannot predict a decision-critical behaviour, compare two or three disposable prototypes against the same inputs and success condition. Work in isolated scratch space. Preserve sanitised steps and results before cleanup, even on failure. Any authorised reuse requires normal engineering and [verification](../prove-it-works/SKILL.md).

For stateful designs, trace the costly failure. Can a stale reply undo a newer edit? Who resolves retries after a restart? Compare storage growth, replay cost and idle resource cleanup at plausible volume when they affect the choice. Turn the deciding case into a check.

Give the choice, its cost, when the alternative wins and a check that would expose a mistake. Separate observations from open questions.

When a choice settles or conflicts with an accepted decision, follow `../record-decision/SKILL.md` if writing is authorised. If unavailable, flag the gap and keep the rationale in chat. Accepted decisions stand until a human approves their replacement.
