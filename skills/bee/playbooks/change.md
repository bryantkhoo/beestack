# Make one code change

Start with the agreed outcome, what must stay true and one example that would expose a plausible mistake. Reuse the brief and evidence from planning when they still apply. Follow Bee's design guidance for decisions that remain open.

## Before editing or dispatching

Follow [Prove it works](../../prove-it-works/SKILL.md) to decide what evidence is needed before implementation. Identify who can exercise the relevant path, where and with which inputs. Use the project verifier or the smallest reliable project command or safe reproduction. Resolve missing prerequisites within scope or hold only the affected work. Missing tools grant no permission to install a verifier.

- For a defect, reproduce it first. When a regression test is inexpensive, write or reuse one and see it fail for the expected reason before fixing the code.
- For a feature, a working surrounding path can be enough to start. Apply the stricter check in Prove it works for a critical invariant.
- For a refactor, capture the behaviour to preserve through the public interface. For example, check which orders appear in an export and in what order. If the baseline conflicts with the requirement, separate the defect from the refactor.

Establish who owns each edit before dispatch. Keep coupled changes with one owner. Use Bee's coordination guidance for independent work.

## Implement and verify

Make the smallest change that meets the requirement. If the requirement exposes a design limitation, reconsider the boundary with that requirement in mind. Trace callers and change them incrementally. Leave unrelated cleanup alone. Revise reversible choices when evidence warrants it and explain why. Pause only affected work for a missing product decision or permission.

Bee checks the integrated candidate independently against the original outcome. Repeat the reproduction or compare the preserved behaviour, and exercise the new behaviour where applicable. A worker's report alone cannot establish success. Investigate failures, repair in-scope defects and rerun affected checks. Preserve the acceptance criteria. For an unresolved claim, give the missing observation and a reproducible next step.

Return to Bee for design records, review, delivery and reporting within the agreed scope. Verify before PR review. If a review leads to edits, repeat affected verification and review against the updated candidate.
