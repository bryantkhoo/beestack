# BeeStack architecture

*Design record · 27 December 2026 · Before implementation*

BeeStack is designed as a portable collection of engineering skills, examples and checks. A working software factory also needs a product repository that can prove its behaviour, an agent runtime, and a delivery system with real permissions. Installing the toolkit alone provides none of those guarantees.

**The design test.** Close one agent halfway through an approved change. Open a different agent on a clean checkout. Can it identify the next safe action, explain the last consequential decision and reproduce the evidence? Then try the reverse. If either handoff needs the original chat, find the missing fact before adding infrastructure.

## Who owns what

| Owner | Responsibility | What stays elsewhere |
| --- | --- | --- |
| Product owner | Purpose, audience, trade-offs, novel interactions, scope and grants | Agents own execution within those bounds. |
| BeeStack repository | Shared principles, reusable workflows, supporting scripts, examples and evaluations | Domain rules and release policy belong to the product. |
| Product repository | Real commands, working examples, vocabulary, architectural constraints, verification and recovery procedures | Shared skills provide the method for discovering these. |
| Agent host | Run tools, manage context and delegate with native capabilities | Durable decisions must survive a change of host. |
| Tracker, version control and CI | Dependencies, patch history, independent checks, merge and environment controls | No second dashboard or duplicate status database in v1. |

Here, a “change” can be reviewed as a merge request, a pull request or a local patch. A local patch alone conveys no permission to publish it.

## A small shared core

Write one portable source per skill. Start with a directory containing only `SKILL.md`. Give it a name, a description that distinguishes a real trigger from a near miss, and a short procedure. Add supporting material only when a run needs it.

| Possible part | When it earns its place | Example for verification |
| --- | --- | --- |
| Entry instructions | Always | Identify the promise, observable result, risk and current revision. |
| Reference | A branch needs detail that most runs skip | What counts as a valid negative control for a retry. |
| Script | The same calculation or check must give consistent results | Compare two exported event counts. |
| Project guide | The task depends on the actual application | Start an isolated instance, check readiness, drive the journey and clean up. |
| Evaluation | The author needs to know if the skill changed behaviour | A plausible patch hides a duplicate credit in the UI. Can the agent catch it? |

The skill should specify its inputs, decision boundaries, evidence, handoff and stop conditions. Use those questions to review the skill. Choose the simplest file layout that works. Call a shared procedure when it owns a real decision. Keep a short local reminder when it saves a context switch. No mandatory inheritance tree, central router, opinionated language stack or custom DSL.

### When instructions take effect

A file has no effect until a host or an agent reads it. The following placements are hypotheses we can test.

| Scope | How it reaches the agent | What can go wrong |
| --- | --- | --- |
| Personal communication | Sync one short source to a managed section of each host’s personal instructions. Check in a fresh session. | Another instruction file takes precedence, or a sync overwrites unrelated preferences. |
| Engineering | A project explicitly adopts a revision and provides its conventions and commands at the entry point. | An upgrade silently changes expectations across unrelated products. |
| Optional skills | Use explicit invocation where the user initiates work. Let the host discover reusable techniques from a precise description where useful. | An exploratory question triggers edits, or a skill is never selected. |
| Delegated tasks | Pass the goal, relevant project guidance, evidence required and the limits of the task in the brief. | A worker cannot see a decision made earlier in the conversation. |
| Permissions | Enforce the actual grant through the runtime and delivery system. | A prompt is mistaken for an access control. |

When one skill needs another, make the relationship explicit. Use a reference for a shared rule, invoke a procedure for a separate decision and delegate only when a fresh perspective or parallel work is worth the cost. A folder name alone creates no inheritance.

### Host integration and upgrades

Test two hosts from day one. Keep discovery flags and tool names at the edge of a shared procedure. Verify what each host loads, including when a skill is called directly. Test a near miss. If a worker cannot receive the same context, give it the relevant decision and verify the result.

Keep personal sync independent of project upgrades. Preview changes, preserve unrelated instructions, detect conflicts and support removal. Keep the evaluation answers out of the installed guidance.

Try an existing installer first. Pin the tool and the selected revision in each consumer. Check for duplicate installs. Upgrade one consumer through a reviewable change and rehearse restoring the prior version. The product’s ordinary checks should still work if the toolkit is absent.

## Which skills fit together?

These are possible responsibilities. Combine two when the second never makes a distinct decision. Start with the first one alone. Use the names here as working verbs until we try them in both hosts.

| Job | Takes in | Leaves behind | Reason to stop |
| --- | --- | --- | --- |
| Explain | A question, what the reader already knows, relevant evidence | An answer the reader can apply | The question is answered. No forced next step. |
| Explore | A curiosity or a possibility | Options, a prototype or an open question | We’ve learned enough for today. |
| Grill | A decision the owner wants to make | A recommendation, consequences, explicit decisions and live disagreements | Further progress depends on a real preference. |
| Bootstrap | A chosen product and constraints | An executable path and project-specific guide | The path or its failure case can’t yet be reproduced. |
| Specify and slice | A commitment and known constraints | A bounded change, expected effects and dependencies | An unresolved fork would materially change the work. |
| Implement | An approved slice and project context | A candidate patch and builder evidence | New risk exceeds the agreed scope. |
| Verify and review | The promise, the project and eventually the patch | Independent results, objections and uncovered risks | A critical claim is unproven. |
| Deliver | A verified candidate and applicable grant | Confirmed action or an actionable hold | The revision or authority has changed. |
| Learn | An actual correction or recurring problem | A local repair or a proposal with a counterexample | The evidence doesn’t justify broadening the rule. |

These jobs can be used separately. An explanation can happen halfway through a review. Exploration can reopen a product decision. A well-specified fix can begin at implementation. The tracker and the actual state of the work determine what’s next.

### What good grilling sounds like

> You said you want the last tile to feel suspenseful, and you want the winner to appear instantly. If the winner is already visible, the tile can’t reveal the result. I’d show the tile first and let a tap skip the pause. That gives up a little time on the first viewing. Would you like to try that beside an instant reveal?

This hypothetical example has a specific conflict, a recommendation, a cost and a cheap way to learn. If the owner prefers instant feedback, keep that decision scoped to the reveal. The agent can still choose how to implement the animation.

A useful authoring exercise is to compare that exchange against “What pacing do you prefer, fast or slow?” Both questions can get an answer. Only the first explains what the answer changes. Test for that distinction alongside factual correctness.

## Knowledge has an owner

| Question | Read or update | Lifetime |
| --- | --- | --- |
| Why does this product exist? | Short product brief, audience, non-goals | Living |
| What does a term mean? Which rule must hold? | Glossary and selected domain rules, with examples | Living when costly or ambiguous |
| Why did we choose this boundary? | Decision record, alternatives and revisit condition | Historical, supersede explicitly |
| Which interaction feels right? | Scoped accepted and rejected examples with reasons | Update after a real decision |
| What did we agree to deliver this time? | Change brief or spec with acceptance and exclusions | Archive on delivery |
| What is still open? | Tracker, dependency links and active owner | Current |
| What actually ran? | Revision-bound results, logs, screenshots and traces | Evidence for the change |
| How can another agent reproduce it? | Project verification guide and feature map | Maintain with the product |

Create records when there’s something worth keeping. Link to the owner of a fact instead of copying it. A test captures one example of a rule. A feature map teaches how to exercise it. A trace shows what happened on one build. The same scenario can justify all three.

When the product disagrees with the approved intent, inspect the history. A moved control can require a guide edit. A missing promised effect can be a regression. An unresolved change in meaning goes back to the owner. Never silently rewrite a requirement or a baseline to bless the implementation.

## From intent to evidence

1. **Explore or commit.** Identify which conversation we are having. For a real change, inspect the project and relevant prior work. State the outcome in the user’s terms. Resolve consequential questions up front. Use a prototype to settle uncertainty where possible. Preserve a new question discovered later and keep independent work moving.
2. **Bootstrap the project.** Agree on language, stack, scale, operational risk and release expectations with the owner. Demonstrate one real end-to-end path, including its failure path. The owner chooses the outcome. The agent chooses the build sequence.
3. **Plan the change.** Give each slice one observable outcome, dependencies and a plausible failure. Prefer small, independently landable vertical slices. A shared migration may need expansion, migration in batches and eventual removal. Keep coupled work under one owner. A ticket, a worker and a merge request can have different boundaries.
4. **Build and check.** Use the smallest idiomatic design that protects the invariant. An interface has to serve a consumer or a genuine substitution need. A pass-through service gets no credit for a hypothetical future. Give a business rule one owner. Let closely resembling concepts evolve separately when their reasons to change differ.
5. **Verify and review.** Run fast checks locally. Exercise the relevant product surface and test recovery. Review the contract and engineering quality independently of the builder for meaningful changes. Add specialists when consequences warrant it. Preserve outputs for this exact candidate.
6. **Deliver or stop.** Check scope, permissions, integration state, evidence and recovery. If a merge triggers deployment, evaluate the combined operation. Confirm the actual outcome. After release, observe the affected journey and use the approved recovery procedure if needed.
7. **Learn.** Fix local failures proportionately. Revisit known gaps when nearby code changes. Periodically compare difficult sessions and propose broader improvements. Changes to shared values and authority require explicit owner approval.

### Verification that earns trust

For a bug with a reliable reproduction, show it fail before the fix and pass afterwards. For new behaviour, choose an expected result from the agreement. Ask what realistic wrong implementation would pass the obvious test. Where practical, introduce that fault in an isolated copy and show the check rejecting it. A harmless refactor should leave the check green. Test-first is useful when it helps answer these questions.

On substantial or risky work, a fresh evaluator starts from the approved brief and relevant product references. It records acceptance scenarios before reading the implementation narrative. It can inspect the diff afterwards. Keep author and verifier evidence distinct. For routine changes a single independent reviewer can cover both correctness and maintainability. Run expensive reliable checks at an appropriate cadence, and make any remaining gap visible.

| Finding | Treatment |
| --- | --- |
| Demonstrated defect, violated invariant or explicit rule | Repair, then rerun affected checks. |
| Complexity concern | Show what a future change would cost and a simpler alternative. The owner can cite a current constraint. The coordinator applies project decisions first, then shared principles. |
| Novel interaction or disputed product meaning | Give the owner a concrete choice, evidence and a recommendation. Continue unaffected work. |
| Important proof unavailable | Use the closest honest alternative. Track the gap with scope, risk, owner and revisit trigger. Hold delivery where the remaining risk exceeds the grant. |
| Unsupported speculation or taste disagreement | Drop unsupported claims. Aesthetic critique is advisory. Escalate a material unresolved conflict once instead of looping. |

For an exact visual migration, protect the reference. For a new layout, compare the meaningful states, mobile behaviour and interaction against a representative approved example. A pixel difference alone cannot judge whether something is delightful. A familiar button can still introduce a novel product decision.

## Resuming in a different agent

Give each initiative one coordinator. Its state lives in ordinary artifacts. The session can be replaced. Reconstruct status from current records before acting. Native execution starts when invoked. A dormant skill cannot restart workers, listen for failures or ensure an overnight run survives.

**Example handoff, illustrative only**

> The approved fixture awards eight test points once per player and match. The first reply was lost after commit. The client now retries. The displayed total looks right, but the durable record hasn’t been checked. Read the issue for the contract and the branch for the current patch. Next, replay the same result, then a distinct match with equal points. Inspect both records. Local edits and tests only. No publication.

When resuming, check the owner, active grants and their expiry, base and head revisions, evidence and pending decisions. Preserve reasoning that version control cannot recover. If the patch, dependencies or relevant base changed, rerun the affected proof. Stop at the agreed budget or after repeated attempts yield no new evidence. Leave the next concrete action and any unfinished branch accessible to the authorised successor.

## Authority and recovery

This is policy design. No permissions are granted by this document. Project owners must configure actual controls outside the candidate’s reach.

| Action | Proposed rule |
| --- | --- |
| Work in a disposable branch | Proceed inside the agreed scope and budget. Separate concurrent writers. A worktree alone provides no security isolation. |
| Publish a change | Requires publishing authority, independent of permission to edit locally. |
| Merge | Allow an approved initiative or a narrow standing category after applicable checks. A missing, stale, skipped or inconclusive required check blocks that automatic action. |
| Change a gate, grant, protected baseline or release policy | Separate scrutiny and appropriate owner approval. The candidate cannot loosen its own conditions. |
| Deploy | Per-project authority. If deployment follows merge, both must be covered first. Keep production credentials away from the worker. |
| Recover | Invoke only a pre-authorised, tested procedure with defined signals. Recheck health. Escalate when unsafe or inconclusive. Agents investigate and prepare a fix. |

No fixed autonomy ladder. A repository can be ready for unattended formatting and unready for a ranking migration. A reversible code patch can still leave irreversible data changes. Base the decision on the actual consequences.

## Deliberate omissions

No permanent scheduler, orchestration daemon, custom package manager, mandatory dashboard, global learning database or forced game engine. Native tools come first. The [roadmap](ROADMAP.md) defines which repeated problems would justify adding machinery.

[Philosophy](PHILOSOPHY.md)
