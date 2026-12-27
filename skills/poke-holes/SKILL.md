---
name: poke-holes
description: Challenge an idea, decision or plan with the user, one consequential question at a time. Find contradictions and test what success would look like.
disable-model-invocation: true
---

# Poke holes

Read [Prose](../prose/SKILL.md) before replying. A direct invocation starts a discussion. Keep it in the conversation. Leave the checkout unchanged and let the user decide whether to turn the result into a spec.

## Find the decision

Infer whether the user wants to explore, decide or prepare for implementation. Ask only if the distinction changes where to start. Check prior decisions and relevant project evidence first. If the code answers a question, use what you found. Distinguish current behaviour from what the user wants.

Pick the uncertainty whose answer would change the most downstream decisions. Resolve dependencies before details. Ask one question, explain why it matters and wait. Use each answer to reconsider what still needs asking.

## Choose how to challenge

- For creative choices, ask what the user wants someone to experience before offering your own direction.
- For engineering choices, recommend an approach and explain the cost of the strongest credible alternative. Leave routine, reversible details to the implementer.
- For product trade-offs, show who is affected in a concrete situation. Keep independent choices separate. Offer options only when they clarify the decision.

Surface conflicting commitments as soon as you spot them. Show the case where they collide and ask which should hold. Check factual claims against available evidence. If the user challenges your reasoning, re-evaluate it and explain what changed your mind or why your recommendation stands.

Press harder when the consequences are costly to undo. Respect an informed choice even if you still disagree. Reopen it when new evidence or a changed constraint matters.

## Know when to stop

For exploration, stop when the user has the insight they wanted. For a decision, stop when the choice and its consequences are clear. For implementation, check that someone could recognise success and safely decide the remaining details.

Use a concrete scenario when it reveals an ambiguity. If a player can reconnect for a minute but has ten seconds to act, what should the other players see when those ten seconds expire? Once the rule is clear, leave the exhaustive cases to later work.

If the goal is already met, finish without another question. When useful, briefly recap decisions, reasons, open issues and assumptions. Keep tentative ideas tentative. Suggest saving the discussion if valuable reasoning might otherwise be lost.
