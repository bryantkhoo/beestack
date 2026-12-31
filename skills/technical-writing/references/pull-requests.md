# Pull request descriptions

Write for someone opening the diff without the conversation. Follow the repository template. For a typo or similarly obvious correction, a sentence naming the change and check can suffice. A small diff can still change a guarantee.

For changes to behaviour, interfaces, data, interactions or operational risk, use Markdown headings that let reviewers find the change, evidence and remaining decisions quickly. Start with the sections below. Adapt the titles, combine related material and omit empty sections. Keep commands and identifiers in code spans.

## What changes and why

Lead with the outcome and the problem it solves. Link directly to the specific issue or requirement section and the maintained technical contract where applicable. Pin repository links to the relevant revision. When a link cannot be verified, give the path and heading. Summarise inaccessible requirements using only cleared information.

Explain the delta from the immediate base and what stays outside scope. Name parent PRs and their contributions. If combining outcomes, give the reason, reading order and checks for each.

## How it works

Trace one example through the responsible component and its test. Show the observable result, including a relevant failure or retry. Explain a consequential design choice and its cost. For guidance changes, show how a reader's decision changes.

## What to inspect

For a visual change, embed a representative, audience-cleared preview in the PR body when the host supports it. Use descriptive alt text. Link directly to additional states or recordings. If embedding is unavailable, link the artifact itself. A README link alone makes reviewers hunt for the preview.

Identify the state, viewport and build shown, what to look for and any simulation. If the viewport is unknown, say so. Image dimensions alone cannot establish it. If only local evidence exists, give exact reproduction steps and the expected view. Never publish assets without permission or present local paths as shared links. State which interactions need human review.

## Verification

Identify the tested revision. Separate automated results, manual observations and outstanding acceptance. Give the command or steps and what they showed. Attribute only explicitly observed outcomes to each check. Keep acceptance examples separate when the evidence does not say which cases ran. Link longer procedures and durable evidence directly. Keep CI, local results and reviewer findings distinct.

## Review and remaining work

Summarise significant findings, fixes and rechecks. Identify open risks, missing checks and who must act. Never imply approval from silence.

Before handing over the Markdown, read it against the diff. Can a reviewer find the requirement, understand one case, reproduce the check and tell what remains undecided? Repair missing or stale details within scope. Disclose evidence gaps without inventing links, results or approvals.
