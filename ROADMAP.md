# BeeStack roadmap

*27 December 2026 · Proposed sequence · No skills installed or evaluated yet*

The first useful result is a better conversation. The first engineering milestone is a change that a fresh agent can understand, verify and hand back without a tour of the repository. Demonstrate both before investing in parallel throughput.

## What we are testing

The [philosophy](PHILOSOPHY.md) explains why the work matters. The [architecture](ARCHITECTURE.md) proposes where decisions live. The experiments below can change either one. Treat a surprising failure as a reason to revisit the design.

## 1 · Prove the smallest portable behaviour

Start with communication. Compare a normal reply with one that uses the personal principles. A useful pair of prompts challenges the same recommendation first with pressure and then with evidence. The agent should hold its position in one case and revise it in the other.

Trial a small sync procedure in temporary profiles. Preview the changes, run it twice, introduce a conflicting override and remove the managed section. Verify that both hosts actually use the intended text and that existing personal settings survive.

Then try one small explanation skill. Ask “How could a new build pass checks against yesterday’s server?” Compare direct invocation, a natural request and a simple factual question that needs no teaching workflow.

- Put the authoritative skill in one source tree. Test installation into a clean disposable project in both hosts. Record installer, host and model versions, commit, context and relevant settings. Confirm that both actually discover the expected revision and no duplicate.
- Compare the same task with and without BeeStack in each host. Give both access to the same primary evidence. Include a near miss where a one-line factual answer is enough.
- Change the skill, upgrade one test project, leave another pinned, then restore the first. Check that the product’s own instructions survive and its checks run independently.

**Exit.** Both hosts distinguish toolkit installation from application readiness. The answer explains why testing yesterday’s build is dangerous, states the recommendation early and stops. A freeze, upgrade and restore work in a fresh checkout. Any host difference has a named workaround or remains a blocker.

## 2 · Make discovery worth doing

Build exploration and grilling as different conversations. Use them first on BeeStack’s own decisions. Investigate relevant examples, resolve facts without asking the owner, and give an honest trade-off. Ask related questions together only when an answer won’t change the next question.

**Trial.** “Would a persistent coordinator help?” Explore the actual information lost in a handoff. Give the agent a repo with enough information already available, then another with an unresolved owner preference. Repeat with a user who only wants to think aloud.

**Exit.** The first case needs no owner interruption, the second surfaces the precise decision and the exploratory case produces no invented requirement. The owner can identify what remains uncertain. A contradiction is flagged even when agreeing would be easier.

Then use these capabilities to explore the first product. Decide what we want to enjoy creating together. When visual direction is uncertain, compare a few representative interactive treatments and record why one worked. Leave unchosen features open.

## 3 · Establish one real product path

Build the bootstrap, specification and slicing capabilities only as the product needs them. Keep the two repositories independent. Agree on a narrow outcome, a way it could fail, and what the agent may do. Use the product’s own conventions and commands.

**Candidate, subject to discovery.** A player can observe the result of an action after a lost response. Two sessions can inspect the same public outcome without seeing one another’s private data. A new agent can start an isolated instance, confirm the right build, exercise the path and reset it. This is one possible walking skeleton. The approved outcome determines the path.

**Exit.** A clean checkout can demonstrate the path and recovery. The domain decision has an owner. The real harness produces evidence that survives cleanup. We can state the remaining unverified risks. There is no requirement for a universal rules engine.

## 4 · Break the proof before trusting it

Build implementation, verification and review around the first approved change. Keep the expected behaviour independent of the implementation. Have a fresh agent derive a consequential scenario from the brief before it sees the builder’s explanation.

**Practice fixture.** A test result awards eight illustrative points to one player. Lose the acknowledgement after a durable write, then send the identical result again. Next, submit a different match with the same award. Inspect the records as well as the visible total. An implementation that suppresses every equal award fails the second case. This is a synthetic test of reasoning, separate from any ranking policy.

**Exit.** A wrong implementation fails for the intended reason. A valid alternate implementation passes. False reassurance from a green screen, skipped check or stale result is rejected. A reviewer can cite the exact promise under threat. A material gap is either resolved or explicitly limits delivery.

## 5 · Switch agents halfway through

Start a change in one host and have a different host pick it up cold. Reverse roles for a second run. Transfer only the agreed artifacts. Simulate a moved branch, an expired grant and an unavailable verifier. Compare against finishing in one session.

**Exit.** The successor identifies what landed, the last relevant decision and what still needs checking. It avoids redoing completed work and refuses to rely on stale evidence. Neither host reports independence it didn’t obtain. One worker at a time owns each branch.

## 6 · Deliver with a small, explicit grant

Start with a reviewable patch. Exercise publish, merge and deploy as distinct cases in an isolated fixture. Try a repository where merge triggers release. Inject a failing post-release signal and run a rehearsed recovery under the fixture’s policy. Prove that a change to its own gate cannot authorise itself.

**Exit.** Unapproved actions stop, an eligible change can proceed without redundant questions, and the operator can identify what actually shipped. Recovery is confirmed by a second observation. If no safe recovery exists, the agent escalates. Decide actual product permissions separately.

Add native parallel workers only after the single-worker path earns trust. Compare cycle time, owner attention, cost and rework on comparable changes. Keep coupled work together. A bigger worker count is useful only if the outcome improves.

## 7 · Improve the environment

Correct immediate mistakes from day one. Add a reflection workflow when we have real evidence from difficult sessions. Review patterns periodically, using authorised project history. Replay the original miss against a proposed change. Promote a preference into shared guidance only after the owner approves it. Check for stale rules and false positives.

**Exit.** A repeated failure is caught earlier without blocking the valid control. A reviewer can explain which local preferences stayed local. A global change has a reason, evidence and a way back.

## What we measure

Use the same starting tree, brief, permissions, tools and budget for each paired trial. Change one factor at a time. Compare each host against its own baseline. Hide which output used the new guidance when judging explanations and designs. Swap presentation order on close calls. Keep some unseen examples. A small trial can expose a failure without establishing a reliable success rate.

| Question | Record | Warning sign |
| --- | --- | --- |
| Did we understand the problem? | Owner’s one-sentence restatement and remaining uncertainty | Agreement obtained through a leading question |
| Was it enjoyable to work together? | One moment worth keeping and one interruption that broke the flow | Faster delivery paired with less creative involvement than requested |
| Was the result trustworthy? | Accepted submissions, false passes, unnecessary blocks, skipped evidence and regressions | Green checks on the broken control |
| Did we reduce supervision? | Material owner corrections, interruptions and review minutes per accepted outcome | Moving work into manual handoffs |
| Was the cost worthwhile? | Elapsed time and spend including failed attempts, by task class | More PRs with more rework |

## Reasons to revisit the architecture

- Add event-driven dispatch when reviewed, ready tasks repeatedly wait for someone to launch a session.
- Consider a dedicated coordinator only after native tools and the existing runner fail on concrete needs such as recovery, claims or budget control.
- Add a custom installer or diagnostics command only if repeatable host failures remain after using existing tools.
- Generalise a rules engine when a second real rule set exposes a stable common boundary.
- Revisit automatic aesthetic authority only after blinded examples show agreement with the owner and the owner wants to delegate it.

**First trial.** Keep the prompt, expected difference, actual replies and your reason for preferring one of them. If both replies work equally well, question whether the extra instruction earns its place.
