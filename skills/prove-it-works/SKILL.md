---
name: prove-it-works
description: Select evidence for a behaviour claim and distinguish a confirmed result, a defect and an incomplete check.
disable-model-invocation: true
---

# Prove it works

Start with the claim. Derive the expected result from the agreed requirement or an independent example. If you only know how the product behaves today, report that observation and keep correctness open.

Choose an observation that separates a convincing mistake from a valid implementation. Check the effect the user relies on. A success message can precede a failed write. Reopen the record if persistence matters.

Use the project's verifier or the shortest reliable check through the relevant public interface. Confirm the candidate, starting state and identity. Use isolated data. Preserve the steps and sanitised result, then clean up what you created.

For a bug, compare the same reproduction before and after where feasible. A useful regression test catches the defect while allowing a different correct implementation. Avoid deriving the expected value with the code under test.

- **Confirmed** means the required observations agree with the expectation on this candidate. Limit the claim to the cases exercised.
- **Defect** means a reliable counterexample contradicts the requirement. One counterexample can settle that question even if other cases remain untested.
- **Inconclusive** means missing, stale or ambiguous evidence leaves the claim unresolved. Identify the missing observation.

Report separate verdicts when different claims have different evidence. Passing checks grant no additional permission to publish or deploy.
