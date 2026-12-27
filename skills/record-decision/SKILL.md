---
name: record-decision
description: Preserve the reasoning behind a consequential architectural choice or propose replacing an accepted decision.
disable-model-invocation: true
---

# Record a decision

Read [Prose](../prose/SKILL.md). Record an architectural decision only when all three hold.

- Reversing it would be costly.
- A future maintainer would struggle to infer why it was chosen.
- A credible alternative had a real advantage we gave up.

Read existing decisions and proposals first. Reuse a matching record, including when updating its status. If a new choice fails any test, say why and stop. In a discussion or review, keep the recommendation in chat.

Follow the project's decision format and location. Otherwise use `docs/adr/` with sequential filenames starting at `0001-short-title.md`. Check for filename collisions before creating a file.

State the status, constraint, choice, strongest alternative, consequences and supporting evidence. Distinguish a proposal from an agreed decision. Omit build steps. Flag missing evidence instead of inventing a rationale.

To replace an accepted decision, link to it from a **proposed** successor. Keep the existing decision in force. The proposal and authorised implementation may share a PR. Only after human approval, including approval of that PR, mark the successor accepted and link forward from its predecessor as superseded. Preserve the original rationale.

Check the status and links. Report the path and any approval still needed.
