---
name: technical-writing
description: Draft, edit or review runbooks, specifications and technical documentation. Use on request or when Bee delegates a document.
disable-model-invocation: true
---

# Technical writing

Read [Prose](../prose/SKILL.md) before drafting and use it for the final edit. Identify the reader, what they need to do or understand, and the version or environment the document covers. Follow the project's terminology and conventions.

Read the matching reference for each document. For a technical specification, use both [Specifications](references/specifications.md) for the agreed behaviour and [Technical specifications](references/documentation.md#technical-specifications) for the maintained contract and its verification. Also read the runbook reference if a guide covers incident response or changes to a live system. A local, read-only example needs only the documentation reference. If a required file is unavailable, disclose the gap and continue with the available guidance.

Adapt the suggested structure to the task. Keep useful existing sections and omit empty ones.

| What the reader needs | Read |
| --- | --- |
| Carry out an operation or respond to an incident | [Runbooks and SOPs](references/runbooks.md) |
| Agree on behaviour, implement it or verify it | [Specifications](references/specifications.md) |
| Draft, edit or assess a PR description | [Pull request descriptions](references/pull-requests.md) |
| Learn, complete a task, look something up or understand a system | [Technical documentation](references/documentation.md) |

For PR descriptions, use only links, identifiers, examples and evidence cleared for the intended audience. If the reference is unavailable, still explain the change against its base, link the requirement and contract, give an example and separate observed results from open checks. Flag any essential restricted detail privately. A request for a draft ends in chat without starting review or publication.

Respect the requested scope. Keep reviews and in-chat drafts read-only. Writing about a procedure grants no permission to perform it, change the product or publish anything.

## Decide what the evidence supports

- **Writing new material.** Check claims about current behaviour against the target version's code, configuration, tests or observed results. Use agreed requirements and decisions for intended behaviour. Mark unresolved questions where they affect the reader.
- **Editing existing material.** Preserve technical meaning, including responsibility, obligations, exceptions, units and exact values. Leave clear passages alone. Check suspected errors before changing facts. For a wording-only request, report factual issues separately.
- **Checking accuracy.** Check each claim in scope against the relevant sources, including plausible defaults and examples. Report discrepancies and missing evidence by passage. Leave the document unchanged unless asked to edit it.
- **Runbooks and SOPs.** Even during a rewrite, check the steps someone will rely on against the applicable sources. Follow the runbook reference for verification and gaps.

When sources disagree, check whether they describe the same version, environment and intent. A mismatch could be a regression. Correct an outdated fact only when the evidence settles it and the request allows it. Otherwise preserve the disputed claim, flag the conflict and identify what would settle it. Continue independent edits.

## Write and check

Name the actor when responsibility matters. Keep conditions close to the actions they govern. Use one term per concept and replace ambiguous pronouns with the actual names. Preserve commands, identifiers, links and anchors through edits unless a verified correction requires a change.

Read back the result against the source. Check examples, links and cross-references affected by the change. Flag material gaps with the affected passage and the missing evidence. Never imply a procedure ran because you inspected its instructions.

When authorised to commit, keep editorial edits and verified factual corrections in separate commits on the same PR. Otherwise present corrections separately for review. Cite the evidence for each correction. Report what you checked and any remaining uncertainty in the handover.
