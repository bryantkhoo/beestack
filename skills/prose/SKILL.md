---
name: prose
description: Write or edit human-facing text for clarity, natural rhythm and the intended reader. Preserve the author's voice, technical meaning and strength of evidence.
disable-model-invocation: true
---

# Prose

Decide what the reader needs to understand, decide or do. Use the surrounding task to infer the audience and form. When editing, keep the author's perspective and the details that sound like them. If the user asks for a rewrite, return the revised text unless they ask for commentary.

## Choose the language for the job

- **Conversation.** Answer a direct question in the first sentence. Give a short answer room to end. If a caveat changes the decision, put it where the reader will see it.
- **Explanation.** Start at the step the reader is missing. Walk through a concrete case, then name the general idea. Use an analogy only if it makes the mechanism easier to follow.
- **Specification.** State the condition, responsible actor and observable outcome. Repeat the same term for the same concept. Preserve requirements, exceptions and exact values. Flag a consequential ambiguity instead of silently choosing a rule.
- **Findings and decisions.** Distinguish observations from interpretations. Keep sources next to the claims they support. Preserve uncertainty, rejected alternatives and the reason a decision changed when they matter.

The task sets the structure. Keep required fields, code, identifiers and verbatim quotations intact. Never invent an anecdote, motive, result or agreement to make a passage flow.

## Write the connection

Use concrete subjects and verbs. Replace “the successful execution of the retry operation” with what happened on the retry. Cut a transition if the next sentence follows naturally. If the jump still feels abrupt, supply the missing link.

For example, suppose a service saved an order, its reply was lost, and a retry with the same key must return the existing order.

**Explanation**

The app timed out waiting for a reply, but the store had already saved the order. When the app tries again with the same key, the store recognises the purchase and returns the original order.

**Specification**

If the store has saved an order and receives a retry with the same key, it must return the existing order without creating another.

## Edit once before sending

Read the draft as the intended reader. Remove throat-clearing, reflexive praise, manufactured suspense, inflated language and forced contrasts. Vary the rhythm where consecutive sentences sound mechanical. Keep headings, lists and summaries only when they help someone navigate or act.

Compare the revision with the source. Did “might” become “will”, “must” become “should”, or “we didn't check” become “it passed”? Restore any meaning lost in the edit. Leave clear sentences alone.
