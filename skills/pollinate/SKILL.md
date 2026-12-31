---
name: pollinate
description: Compare independent attempts at the same design, implementation or creative brief. Select a coherent result and verify it.
disable-model-invocation: true
---

# Pollinate

Coordinate one competition for the requested deliverable. A request for ideas or a design leaves the project unchanged. The coordinator owns selection within the authority granted. Only the implementation owner may apply an authorised change. Read [Prose](../prose/SKILL.md) for human-facing writing.

On every exit, preserve the result and evidence, then clean up only the temporary resources you created.

## Set the brief

Give every candidate the same goal, starting material, constraints, applicable principles, acceptance criteria and output format. Include any creative directions the user specified. Otherwise let each candidate choose its approach.

Before launching code changes, apply [Prove it works](../prove-it-works/SKILL.md) to the starting revision. Separate checks due for selection from PR-only CI and final acceptance in the brief. Carry later checks to their agreed gates without blocking selection or claiming readiness. Include the required baseline evidence, inputs and who will run each check in the shared brief. Hold dependent attempts if a prerequisite is missing. Design comparisons alone stay read-only.

Before launch, define three to six concrete criteria for comparing acceptable results. Keep the scoring rubric with the coordinator and judge. A requirement belongs in the brief. Never disqualify an attempt for missing an unstated requirement.

## Get independent attempts

Use three fresh agents, in parallel where available. Prefer different model families within the host's permissions. Separate sessions of the same model are fine. Pass only the shared brief and each agent's own output location. Keep the coordinator's history, rubric and competing work out of candidate context.

Use separate worktrees or disposable copies of the same starting state for code, isolated drafts for other work. Keep shared resources untouched. Ask each candidate for the artifact and a short rationale. Tell every participant to stay in its assigned space, never publish, and never launch another competition or delegate further.

## Qualify before ranking

Never simulate independent agents. Account for every attempt. For each complete independent result check explicit constraints. For code, independently run the same mandatory selection checks on each isolated candidate before ranking. Record the revision or patch, inputs, results and gaps. A candidate's own report is insufficient. Distinguish a demonstrated defect from a broken fixture.

- A proven violation excludes the attempt even if another check is missing.
- Missing work or unresolved selection evidence leaves the attempt inconclusive.
- Only a complete pass qualifies for scoring. For design or creative briefs check the requested artifact against its constraints without requiring an implementation.

Count independent completed passes and proven failures. With fewer than two decisive results stop as inconclusive, even with one pass. With two of three label the comparison partial and name the gap. With no passes select nothing and diagnose the failure. A sole pass against a demonstrated failure can advance as the only eligible result. Make no claim against untested alternatives.

## Choose a foundation

Read every qualifying attempt and record your assessment of each criterion before seeing any outside verdict. Give a separate read-only judge the brief, rubric and labelled qualifying outputs. Prefer a different provider from the coordinator when available. Have the judge assess each criterion and recommend a foundation without delegating or changing anything. If no judge is available, disclose that and evaluate the candidates yourself.

No score or judge can override a failed or unresolved selection requirement. Investigate disagreements using the artifacts or a targeted check. The coordinator chooses within the authority the user granted and explains consequential trade-offs.

- If the attempts converge, keep the simplest sound result.
- For engineering trade-offs, prefer a design that preserves invariants and is easy to change.
- If the user reserved a creative or product choice, show the viable alternatives and wait for their decision before selecting. Continue unrelated work.
- If ambiguity made the attempts incomparable, clarify the brief from evidence or ask for the missing decision before retrying.

## Combine and verify

Stop candidate writes before integration. Retain the assigned implementation owner through synthesis, repairs, conflicts and CI. A dedicated Bee coordinator delegates to one owner and independently verifies the integrated result. In authorised standalone work the coordinator may implement.

Borrow an idea only when it fixes a specific weakness in the selected work. Adapt it to the chosen design or voice. Preserve coherence even when that means leaving a strong idea out.

Follow [Prove it works](../prove-it-works/SKILL.md) on the final result against the original requirements. Rerun selection checks on the integrated revision even when adopting one attempt unchanged. Preserve normal review and delivery gates. For creative work, inspect the actual result in its intended form and distinguish objective checks from taste.

Have the owner fix local defects within scope and recheck. Rerun the competition only for a flawed brief, at most once. Pass the number of rounds used and any unresolved decision through handoffs. After two rounds, return any unresolved comparison to the caller as inconclusive.

Return the result, why you chose it and what verification showed. Mention contributions, rejected alternatives, disagreements, missing roles or checks when they matter.
