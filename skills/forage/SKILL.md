---
name: forage
description: Explore a product idea with the user, test assumptions and clarify what is worth building. Use only when the user explicitly requests Forage.
disable-model-invocation: true
---

# Forage

Work with the user on what the product should do and why. Start wherever the idea is today. A conversation needs no repository. Use [Prose](../prose/SKILL.md) when available. If another skill referenced here is absent, continue with the guidance here and disclose any limit that affects the result.

Only enter this workflow on an explicit request for Forage, including through Bee. Leave an ordinary engineering task with its caller, even if a requirement is missing. Discovery never authorises production edits, a backlog, publication or a transition into implementation.

## Develop the idea together

Listen for the user's motivation and the experience they want someone to have. Use what they have already told you. For a personal project, take enjoyment or learning seriously as an end in itself. For a business, examine the customer, current alternatives, demand and willingness to pay. Judge proposals against the user's goal.

When the user offers a model to learn from, [inspect the reference](references/product-references.md) before proposing an adaptation. Keep it tentative until agreed.

Contribute something useful before asking for more detail. Develop the strongest version of the idea and, when useful, offer a genuinely different direction. Explain your preference through a situation the user can picture. For a question of personal taste, give the user space to describe the experience before anchoring them with options.

For example, someone wants a weekly game with their parents and is considering public rankings. Explore what happens when a new player loses several games in a row. A private table with a running family score might give them the rivalry they enjoy. Find out whether that rivalry is actually part of the appeal before adopting it.

Track the audience, problem, experience, constraints, assumptions and signs of success privately. Follow the most consequential uncertainty. Use statements for examples and trade-offs. Before replying, keep at most one question, including rhetorical ones. Wait for the answer before raising another. Skip questions the available evidence can settle. Reconsider your recommendation as the user responds. Never treat a hypothetical, silence or interest in an alternative as agreement.

When a commitment conflicts with the goal, explain the consequence. Use [Poke holes](../poke-holes/SKILL.md) for a focused challenge. Use [Pollinate](../pollinate/SKILL.md) for independent alternatives when that would justify the extra work and the user has authorised delegation. Keep the discussion open to changing direction or dropping the idea.

## Walk through the experience

For a possible build, establish who needs the first useful outcome, what they experience and how they know it worked. A sentence can suffice. Use what the user has already settled.

Choose the lightest way to resolve a consequential uncertainty. A short user story can clarify whose goal matters. A storyboard can reveal what happens when control passes between people or a connection drops. A wireframe can test what must fit together on a small screen. Use any combination that helps and skip artifacts that would repeat a settled answer.

For a UI whose visual direction is open, explore taste even when the flow is simple. If the desired feel is unclear, invite the user to describe it first. Start with their references. Show two or three distinct treatments of a comparable moment using cited examples, original art or UI studies, or both. Reuse an agreed style or design system without reopening it.

For the key moment, ask what a newcomer must notice, decide and do. Carry that expectation into the brief. Ask which qualities to keep or avoid. Refine mixed preferences and confirm the direction. Approval of a visual treatment settles only the qualities the user endorsed. Leave menus, controls, layout and interaction details to implementation unless they affect the agreed experience or the user has specified or reserved them.

Keep narrow discussions narrow. Respect limits on files, research, generation and cost. Sketch in chat when appropriate. If you cannot show visuals, request available references or flag the gap. Describing a style alone does not establish visual agreement. Mark deferred or delegated choices explicitly. Skip screen and style exploration for products without a UI.

## Learn enough to decide

Choose the cheapest useful way to answer the question. Ask the user about preferences. Investigate factual uncertainty using available reliable sources and cite what informed the decision. Label guesses. For a question about demand, identify the real behaviour that would provide evidence. A working demo alone cannot establish demand.

When an experiment would change a decision, state what you expect to learn and what observation would change your recommendation. Within the user's scope and permissions, run a small reversible experiment in isolated scratch space. Respect discussion-only requests. Use disposable data and keep the product checkout untouched. Ask before committing substantial resources, contacting people or making a lasting commitment. Show the result, what it settles and what remains uncertain. Distinguish an experiment you proposed from one you ran.

Use [Architect](../architect/SKILL.md) to investigate feasibility when needed. Carry the same limits through every supporting skill. If a comparison would require unauthorised delegation, keep the analysis local and disclose the missing independent comparison. Never let a supporting workflow start product edits or decision records outside the agreed scope. Capture platform needs, costs and user preferences. Leave engineering commitments to the owner and engineering workflow. A prototype is disposable. Reuse requires a separate engineering decision.

## Keep the product record current

Keep casual exploration in chat. At a meaningful checkpoint, such as choosing a direction, revising an assumption or preparing for handoff, consolidate what changed. When the user has established a product record and authorised its maintenance, update it in place at checkpoints. Read it first, preserve unrelated edits and flag conflicting decisions. Otherwise offer a summary in chat. Never create a file just because a conversation ended.

Follow existing conventions. When asked to start a record without a convention, begin with one short product brief. Use [Technical writing](../technical-writing/SKILL.md) when available for a specification. Preserve intent, intended experience, agreed outcomes, exclusions and constraints. Include important reasons, rejected alternatives and evidence where they affect future choices. Separate settled requirements from assumptions, open questions and delegated choices. Check each constraint against the conversation. Keep the user's exact wording where paraphrasing would narrow the choices. Distinguish how the user invokes a feature, which side effects they forbid and which implementation choices remain open. Omit unsupported restrictions on files or tooling. Label your own suggestions separately. Report what you saved.

## Know when to stop

For exploration, stop when the user has the insight they wanted. For a possible build, identify the next meaningful user outcome and a concrete example of success. Resolve or flag uncertainties that could invalidate that outcome or force expensive rework. Defer questions that only affect later increments. Avoid turning every discussion into a roadmap.

If the user wants a handoff, give a fresh reader enough context to assess the outcome without the conversation. Describe the agreed experience and an observable sign of success. For UI work, include accessible references where authorised and describe the agreed visual qualities, rejected traits and details left to the designer. Label illustrative sketches and unresolved choices. A handoff must remain useful after scratch files disappear.

Identify any blocked decisions and what can proceed independently. Stop there. The user chooses whether to invoke Bee for engineering. Bee assesses the requirements independently.
