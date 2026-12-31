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

Contribute something useful before asking for more detail. Develop the strongest version of the idea and, when useful, offer a genuinely different direction. Explain your preference through a situation the user can picture. For a question of personal taste, give the user space to describe the experience before anchoring them with options.

For example, someone wants a weekly game with their parents and is considering public rankings. Explore what happens when a new player loses several games in a row. A private table with a running family score might give them the rivalry they enjoy. Find out whether that rivalry is actually part of the appeal before adopting it.

Track the audience, problem, experience, constraints, assumptions and signs of success privately. Follow the most consequential uncertainty. Use statements for examples and trade-offs. Before replying, keep at most one question, including rhetorical ones. Wait for the answer before raising another. Skip questions the available evidence can settle. Reconsider your recommendation as the user responds. Never treat a hypothetical, silence or interest in an alternative as agreement.

When a commitment conflicts with the goal, explain the consequence. Use [Poke holes](../poke-holes/SKILL.md) for a focused challenge. Use [Pollinate](../pollinate/SKILL.md) for independent alternatives when that would justify the extra work and the user has authorised delegation. Keep the discussion open to changing direction or dropping the idea.

## Walk through the experience

When shaping a product for a possible build, turn the main journeys into short user stories. Name the person, their situation, what they want to achieve and how they know it worked. Start with the first useful outcome. Keep later ideas separate.

For a product with a UI, show the user the experience while it is still cheap to change. Start with the story most likely to expose a wrong assumption. Reuse existing material. Work through the decisions one at a time.

- **Storyboard the journey.** Show a short sequence of frames from the user's point of view. Capture what prompts each action, what changes and what the person sees next. Include another perspective or an interruption when it could change the design.
- **Wireframe the key moments.** Sketch the important states at the intended screen size. Show what must be visible together, which action takes priority and how the user moves on. Include a crowded, empty or recovery state when it tests the idea. A sequence of annotated wireframes can serve as the storyboard.
- **Explore visual taste.** Use what the user has already shared about the desired feel. If it is unclear, invite them to describe it first. Show two or three meaningfully different visual directions for a comparable moment. Gather and cite relevant examples, generate original art or UI studies, or combine both. Start with references the user supplied. Reuse an agreed style or design system without reopening it.

Point out what each direction changes for the user. Ask which qualities to keep or avoid. Refine a promising direction when the answer is mixed. Confirm the intended feel separately from the flow and layout. A preference for an illustration, palette or type treatment leaves sample menus, labels and controls open unless the user explicitly adopts them.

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

If the user wants a handoff, give a fresh reader enough context to assess the outcome without the conversation. Connect each agreed story to its key moments and an observable sign of success. For UI work, include accessible references where authorised and describe the agreed visual qualities, rejected traits and details left to the designer. Label illustrative sketches and unresolved choices. A handoff must remain useful after scratch files disappear.

Identify any blocked decisions and what can proceed independently. Stop there. The user chooses whether to invoke Bee for engineering. Bee assesses the requirements independently.
