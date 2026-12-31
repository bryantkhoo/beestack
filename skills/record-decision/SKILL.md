---
name: record-decision
description: Preserve the reasoning behind a consequential architectural choice or propose replacing an accepted decision.
disable-model-invocation: true
---

# Record a decision

Read [Prose](../prose/SKILL.md). First check accepted decisions and open proposals. If the change contradicts an accepted decision, use the replacement procedure below even when the change is cheap or obvious. Reuse any matching proposal. In a discussion or review, keep the proposal in chat.

For a new choice that conflicts with no accepted decision, record it only when all three hold.

- Reversing it would be costly.
- A future maintainer would struggle to infer why it was chosen.
- A credible alternative had a real advantage we gave up.

Reuse a matching record. If a new choice fails any test, skip the record and return to the caller. Keep read-only requests in chat.

Follow the project's decision format and location. Otherwise use `docs/adr/` with sequential filenames starting at `0001-short-title.md`. Check for filename collisions before creating a file.

State the status, constraint, choice, strongest alternative, consequences and supporting evidence. Distinguish a proposal from an agreed decision. Omit build steps. Flag missing evidence instead of inventing a rationale.

To replace an accepted decision, link to it from a **proposed** successor. Keep the existing decision in force. The proposal and authorised implementation may share a PR. Identify the decision being replaced and the consequence in the PR and any handoff. Before landing an incompatible change, require explicit human approval of the proposal or of a PR that clearly includes it. General permission to merge, green checks and silence cannot approve the decision. If the proposed choice changes materially, renew approval. After approval, mark the successor accepted and link forward from its predecessor as superseded within the granted scope. If the records cannot be updated, report the outstanding update. Preserve the original rationale.

Check the status and links. Report the path and any approval still needed.
