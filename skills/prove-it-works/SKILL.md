---
name: prove-it-works
description: Establish how to verify a change before implementation, then judge the evidence against the requirement.
disable-model-invocation: true
---

# Prove it works

## Decide when evidence is due

For each requirement, identify the observation, who can make it and the earliest gate it controls. Respect explicit timing and stricter project rules. If timing is unclear and changes what can safely proceed, clarify that point before the affected work.

- **Before implementation or dispatch**, demonstrate a way to exercise the change and detect the relevant mistake. Apply the defect, critical invariant and first-path rules below.
- **Before PR readiness**, exercise the implemented behaviour on the integrated candidate. Require the checks promised for this PR, the [required review](../review/SKILL.md#choose-independent-coverage) and required CI. A draft may be needed to obtain evidence.
- **Before milestone acceptance**, verify the combined journey, require the [independent integration audit](../bee/playbooks/execute-plan.md#decide-whether-to-continue) and obtain any required external evidence. A journal audit cannot substitute. Keep merge approvals separate. Enforce each gate at its agreed boundary.

For example, touch emulation that can detect incorrect reveal distance allows work on a swipe when physical reach is reserved for final acceptance. Verify the gesture in emulation before calling the PR ready for review. Record the device, tester and outstanding observation, or say which are unavailable. Leave physical reach and the milestone unconfirmed. If hardware is the only way to observe the behaviour under development, or a physical test is required up front, hold that work.

## Before implementation

Start with the claim. Derive the expected result from the agreed requirement or an independent example. If you only know how the product behaves today, report that observation and keep correctness open.

Choose an observation that separates a convincing mistake from a valid implementation. Check the effect the user relies on. A success message can precede a failed write. Reopen the record if persistence matters.

Before changing behaviour, confirm you can drive the affected system and observe the result. Try the smallest safe check on the current version or use recent evidence for the same setup. For an ordinary feature, the surrounding path is enough to start when it lets you supply the required inputs and observe the relevant effect. Feature-specific assertions can come with the code.

Before implementing or dispatching each task, match each observation due to start work to a demonstrated capability. If a task needs a new capability, establish and exercise it within scope first. For example, seeing two clients join a room does not demonstrate that you can interrupt a connection and inspect a seat. Prove you can perform those actions before delegating reconnection. The new feature itself need not work yet.

When building the very first runnable path, there is no current version to exercise. Confirm the tools and isolated inputs are available, define the observation first and build only enough to run that check. Demonstrate the path before starting dependent features. An unavailable existing environment does not qualify. The rules for defects and critical invariants still apply.

For a bug, reproduce the failure first. Treat a guarantee as critical when the project marks it critical or a violation could expose private data, grant unauthorised control, corrupt durable state or duplicate an irreversible effect. For a critical invariant, show the check rejects a known violation. For example, feed a duplicate payout to an isolated fixture and confirm the check catches it. A setup error proves neither. If you cannot demonstrate the failure safely, pause the affected change and explain what is missing.

For consequential decisions involving calculations or interacting rules, trace the expected answer back to raw inputs and agreed rules. Recompute any production decision the check would otherwise trust, such as eligibility or a subtotal. Vary relevant settings across a boundary. When authorised to test, change an upstream decision in isolation and confirm the check rejects the resulting internally consistent answer. Use hand-worked examples or a small reference model. State which combinations remain untested.

When a check is unavailable, establish it within scope or pause at the gate it controls. Never defer a required start check to acceptance. Continue independent work. For planning alone, describe the prerequisite and how to confirm it. A request to assess existing work never requires changing it.

## Check visual requirements

When appearance or spatial relationships matter, derive the expected view from the brief or approved reference. Exercise the rendering path before dispatch under the same capability rules above. Inspect the first representative implementation against the agreed direction before extending it across screens. Include the primary task even when the landing screen looks complete.

Inspect the integrated result at the relevant sizes and states, including a crowded or transitional state where it could fail. Compare each required relationship with what is visible. Record the revision, state, viewport, evidence and discrepancy. A passing interaction test or saved screenshot alone cannot establish appearance.

Compare endorsed qualities such as composition, lighting and character prominence across screens. Check how a newcomer could identify the current state, next action and consequence. Inspect visible cues with no walkthrough. Only user observation can establish comprehension. Keep subjective acceptance with the user.

## Check the result

For privacy, inspect each audience’s complete view, including alternate representations after recovery or settlement. Compare event timing when silence is part of the contract. For competing actions, test both orders and real contention at the shared boundary. Check the expected effects of distinct operations and a single effect for retries of one successful operation.

For reference-inspired changes, compare the integrated result with the intended improvement in the same scenario. Check the observable effect and preserved constraints. Report gaps in reference evidence separately from product test results.

Use the project's verifier or the shortest reliable check through the relevant public interface. Confirm the candidate, starting state and identity. Use isolated data. Preserve the steps and sanitised result, then clean up what you created.

Compare expected checks with the cases actually executed. Inspect skips, filters, empty suites and disabled jobs even after a successful exit. Distinguish passed and failed checks from skipped (excluded), blocked (a prerequisite is unavailable) and unverified (no reliable result). Name missing cases, the reason and how to run them. Hold the gate for any required observation still missing.

When adding or changing CI, make the job fail if a required case fails, skips or disappears, even if the suite exits successfully. Prefer the runner’s structured results. In isolation, exercise the actual job command with each fault and a genuine pass. Preserve other failures and allow optional skips.

For recurring omissions in any suite, propose a repeatable safeguard. Follow [engineering practice](../bee/playbooks/engineering.md) when available. Keep read-only assessments in chat.

## Preserve evidence before cleanup

For each claim supporting a gate or consequential decision, make the check repeatable from the handoff. Link existing tests or durable, authorised artifacts. Include the tested revision and relevant base, environment, necessary setup, inputs (including seeds), command or manual steps, expected observation and sanitised result. For custom probes preserve the code or enough detail to recreate it. A count or a temporary path alone cannot support the claim.

Before deleting the only copy, check that a fresh reviewer can recover the evidence without the worker, private journal or temporary plan. If evidence is lost, rerun or replace the check within scope. Otherwise mark the claim unverified and hold only the gate it controls. Label incidental observations separately. Never publish restricted material or require a new report for routine checks.

## Reuse evidence

Keep the check, outcome, evidence link and conditions that could invalidate it together in the existing record. On a new revision, compare the intervening changes, dependencies, inputs and environment. Reuse unaffected observations with their original revision and explain why they still apply. Rerun affected or uncertain checks. During iteration, run the smallest checks covering the change and its consumers. For example, inspect a colour edit in the affected states without replaying unrelated recovery tests. Changing snapshot decoding requires recovery tests even if the wire format stayed fixed. Always perform required current-revision checks, required review and combined milestone verification.

## Judge the result

Check each meaningful increment. Rerun the same reproduction against the fix and check the integrated result. A useful regression test catches the defect while allowing a different correct implementation. Avoid deriving the expected value with the code under test.

For confirmed defects, including review findings, keep a regression test when practical. Show it fails for the expected reason on the broken revision and passes after the fix. Use an isolated copy if needed. If impractical, preserve the reproduction and explain the gap. For stateful logic, consider seeded replay, invariant checks or fuzzing where they expose risks missed by examples. Preserve failing inputs.

- **Confirmed** means the required observations agree with the expectation on this candidate. Limit the claim to the cases exercised.
- **Defect** means a reliable counterexample contradicts the requirement. One counterexample can settle that question even if other cases remain untested.
- **Inconclusive** means missing, stale or ambiguous evidence leaves the claim unresolved. Identify the missing observation.

Report separate verdicts when different claims have different evidence. Passing checks grant no additional permission to publish or deploy.
