---
name: create-verifier
description: Create a project-local verification skill and prove one user journey. Use on explicit request to set up reusable verification for an application.
disable-model-invocation: true
---

# Create a verifier

Leave the next agent enough information to run the application and check a behaviour without this conversation. Work within the application's existing local development environment.

## Find a path through the product

Read the project's instructions, documented commands, tests and fixtures. Identify the surface a user actually touches, the state needed to exercise it and an observable result that could reveal a defect. If several apps are plausible and the request doesn't identify one, ask which to cover.

Prefer the project's working tools. Try them in an isolated local workspace with disposable data. Check readiness and confirm you are exercising the intended build. A server answering on a familiar port could be an old instance. For a CLI, check the executable path and use a fresh data directory.

Limit project edits to the verifier directory and its optional discovery link. Add a small helper there only when existing commands are insufficient. Keep production code, dependencies and shared environments unchanged. If the design prevents observation, describe the missing capability and suggest the smallest separate change. Never use real customer data or expose credentials in evidence.

## Write one project skill

Pick a short lowercase app slug. Look for an existing verifier first. Confirm its resolved path stays in this project before writing through a link. Reuse its location and preserve local knowledge. Stop on conflicting targets or edits you cannot safely reconcile.

Use the project's existing skill conventions. Otherwise write `verify-<app>/` under `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. If the project uses both, keep one real directory under `.claude/skills/` and link the Codex entry to it with a relative symlink. Preserve an existing canonical directory. Never replace an unrelated path. If linking is unavailable, report which host remains unconfigured.

See the [worked example](references/feature-map-example/verifier.md) and its [feature map](references/feature-map-example/features/README.md). In the generated skill name the entry file `SKILL.md` and point feature links back to that filename. Replace every example detail with facts from this checkout. All commands should run from the project root. Keep the result self-contained.

- **SKILL.md** needs YAML metadata with the directory name and a description identifying the app and when to use it. Explain how to start, check readiness, perform actions, collect evidence and clean up. Link the feature index. Tell the reader how to recognise a wrong build, failed setup or missing prerequisite.
- **features/README.md** links to the mapped journeys. Seed up to five important features, prioritising the requested change and risky behaviour. State what remains uncovered.
- **features/<journey>.md** gives starting conditions, concrete commands or stable selectors, expected observations, their sources and what would count as a failure. Include the effect behind the visible result when they can disagree. Keep shared setup in the entry point.

An observed result can describe current behaviour. Claim correctness only against an independently justified expectation, such as an accepted requirement or a relevant behavioural test. Label unsupported observations as characterisation. If sources disagree, record the discrepancy and surface consequential decisions to the owner. Never change an expectation just to make the run pass.

## Prove the instructions

From clean state, follow the written procedure for one mapped journey. Use the public interface. Save the command or action, build identity, expected and actual results and sanitised evidence outside the disposable state. Clean up only resources created by this run, even on failure. Confirm the evidence is still readable afterwards.

Repair mistakes in the instructions and retry. Report a demonstrated mismatch as a defect. Report a missing prerequisite, wrong build or insufficient evidence as inconclusive. If blocked, mark any unfinished verifier as unproven and explain what is missing.

Return the verifier path, journey exercised, verdict, evidence location and coverage gaps. Distinguish mapped journeys from those actually run. If only current behaviour was established, say so explicitly.
