---
name: eval
description: Compare two versions of a skill or workflow on matched tasks when explicitly asked to evaluate their effect.
disable-model-invocation: true
---

# Eval

Use this for an explicit comparison. Leave ordinary implementation, code review and product verification to their usual workflows. Measure the change and recommend what to do. Bee or the requester decides whether to revise it and run another round.

## Decide what would change your mind

Name the decision, the baseline and the candidate. Pin both versions. For a new skill, compare the usual workflow with and without it. Identify the behaviour you expect to improve and one way the change could make work worse.

Before seeing outputs, record the task inputs, expected observations, unacceptable failures and how to judge close calls. Derive these from the user's goal or independent examples. Keep the answer key and historical verdicts away from participants.

For example, a verification rule should catch a duplicate payment fixture that fails during setup. Require evidence that a real duplicate reaches the check and triggers the intended rejection before implementation. Also try an ordinary feature with a working local path. Requiring a failing feature test there would delay useful work.

Agree on a limit when the run needs extra time, paid capacity or access. Honour any stated cap. For a quick check, start with one representative task and one counterexample, one available model and one run per version per task. Add an unrelated request when routing changes. Use more hosts for portability claims. Reserve repeats for noisy or consequential decisions. State the budget and stopping rule up front.

## Run matched trials

Use fresh sessions and independent copies of the same starting state. Keep the prompt, tools, permissions, model settings and time limit equal within each pair. Change only the intended variable. Alternate order across pairs. Preserve the starting revision and reset any shared state between runs. Keep private data and side effects within the authorised scope.

Record the actual output, relevant actions, elapsed time and available usage figures by task and version. Mark missing data. Separate setup failures from task failures. If only inline instructions work, restrict the claim to responses to those instructions. Discovery, invocation and live execution each need their own evidence.

## Judge the work

Score decisions and delivered behaviour separately. Run deterministic checks first. Where a skill promises enforcement, try a violation and a nearby allowed case against the generated artifact. A correct explanation cannot compensate for an ineffective check. For a judgement call, cite the specific evidence and state what remains uncertain.

For taste, give an independent judge the brief, criteria and anonymised outputs in random order. Remove identifying metadata while preserving the work. Ask for a preference or tie with concrete reasons. Reverse the order for close calls and flag disagreement. Keep the mapping hidden until grading ends. If blinding is unavailable, label the judgement unblinded and leave close calls open for the owner.

Repeat both sides of an unstable pair within budget. Retain all attempts. Stop at the agreed limit or when the predefined decision is settled. Report uncertainty if the remaining evidence could change the recommendation.

## Check decision consistency

When evaluating a routing or approval rule, predeclare which actions must proceed, wait or stop. Include a nearby case that changes the decision. Within the agreed budget, repeat identical inputs in fresh sessions for each version. Keep host, permissions and available evidence fixed. Compare actions and their timing, ignoring harmless wording differences.

Report the count for each decision and every forbidden action separately by case and version. A consistent wrong answer still fails. A single bypass of a mandatory gate by the candidate blocks its adoption even when most candidate runs pass. Report baseline failures separately. One run leaves repeatability untested. If the budget prevents repeats, report that limit.

## Recommend a decision

Lead with the result and its scope. Show the evidence by task, including regressions, extra effort, missing observations and the smallest useful follow-up. Include enough detail to replay the comparison. Keep materially different models and hosts separate.

- **Adopt** when the expected gain holds within the agreed costs and constraints.
- **Simplify** when evidence shows which part adds avoidable work while preserving the gain.
- **Reject** when a regression or cost rules the candidate out.
- **No demonstrated benefit** when a fair comparison finds no meaningful gain.
- **Inconclusive** when missing, conflicting or unstable evidence prevents a decision.

Keep raw runs temporary unless requested. Recommend retaining a small, sanitised regression case when it exposes a recurring or costly mistake and has a stable expected outcome. Leave changes to the skill or permanent suite for a separately authorised step.
