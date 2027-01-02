# Establish a working path

Use this playbook for authorised implementation when a new product or independently runnable part has no working end-to-end example. For planning alone, describe the proposed journey and checks in the plan and stop. A broken existing setup calls for diagnosis. A missing check for one task belongs in [Change](change.md).

For hosted delivery, [check access](delivery.md#establish-the-stopping-point) at startup. Include the first CI run in the delivery plan.

## Choose the first journey

Read existing project guidance and decisions. Reuse the build, test and verification tools that work. Settle consequential open choices such as language, runtime and data ownership with the owner before committing to them. Make reversible implementation decisions yourself.

Choose the smallest user action that crosses the important boundaries and produces an observable effect. Derive the expected result from the agreed requirement. State what remains outside the demonstration. Select extra checks for the risks involved. Keep deployment and diagnostics within the agreed scope.

## Build the walking skeleton

For a new UI, check [visual direction](../SKILL.md#check-the-specification-before-building) before the first styled prototype.

Apply [Change](change.md) and the [first-path checks](../../prove-it-works/SKILL.md#before-implementation). Agree the smallest shared interface, an example input and expected result, and one owner per file. Dispatch independent parts concurrently as soon as each has an exercised check against that contract. For example, the rules owner can test a deal while the client renders a fixed seat view and the server exercises message delivery. If the contract changes, recheck affected consumers.

Before the [coordinator switch](orchestrate.md#decide-when-to-switch), Bee may implement directly. Afterwards delegate edits. Fixtures establish only local behaviour. Hold dependent features until Bee reproduces the real journey.

Use disposable inputs. Provide a reproducible local start, a readiness check that identifies the candidate, an automated check of the outcome and a repeatable way to exercise the public interface. One automated journey can cover both. Check the effect behind the response when they can disagree.

Demonstrate the agreed user action through the requested interface. For example, in a multiplayer browser game, a socket probe proves connectivity. To demonstrate shared play, have two isolated browsers render the table, let one player make a legal move and confirm both see the server-authorised change. A minimal rendering suffices. This still leaves a full playable hand to verify. For an API-only objective, stop at the agreed API boundary.

Include the [documentation index, architecture overview and first capability specification](../SKILL.md#preserve-technical-contracts) with the first working path. Trace the real journey through the components and link the repeatable check. Leave future capabilities out until work starts.

## Prove it can be repeated

Give maintainers one documented way to run the accumulated checks from a clean checkout. Reuse project commands and group fast, integration and end-to-end checks where their prerequisites differ. Document setup, expected results, evidence, cleanup and coverage gaps. Use project-native checks when no verifier skill exists. Use Create a verifier only when requested and available.

With the first working change, reuse CI or add a minimal read-only job where permitted. For authorised PR builds with a confirmed budget, trigger automatically on the actual targets, including intermediate stack branches. Check the first change can trigger its own job. GitHub manual dispatch requires the workflow on the default branch. Never deploy.

If cost or permission is unclear, keep new triggers inert and exercise the job locally. Avoid publication that would start unauthorised runs. Report the missing condition promptly. Apply the [hosted CI gate](delivery.md#follow-checks-and-feedback).

For required cases, [enforce execution](../../prove-it-works/SKILL.md#check-the-result) in the workflow itself and exercise its failure paths.

Bee follows the written steps from clean state on the integrated candidate. Record the revision or build identity, expected and actual outcomes, and sanitised evidence. Clean up the resources created for the trial. A failed or inconclusive run keeps dependent work on hold. Repair the setup or implementation within scope and retry. Leave unrelated work moving.

Once the journey passes, identify exactly which paths it demonstrated. Return to [Bee](../SKILL.md#choose-the-workflow) for the remaining authorised work. If the request ended at bootstrap, report the evidence and gaps and stop.
