# BeeStack

A toolkit for giving coding agents a goal, room to work and a way to show what happened.

## Why I’m building BeeStack

I don’t think there’s one right way to run a team of engineers. I’ve learnt a lot from how other people run theirs and, over time, formed my own opinions about what works for mine.

I feel much the same way about coding agents. If I like how someone gets an agent to verify a bug fix, I can try that one idea without adopting their entire workflow.

BeeStack is my attempt to figure out how I want to work with my agents. As the tools evolve and I try these skills on my own projects, I expect I’ll change my mind quite a bit.

## Work with Bee

[Install Bee and its skills](skills/README.md) to investigate a question or make and verify a change. Use [Poke holes](skills/poke-holes/SKILL.md) to work through an idea one question at a time. Bee uses [Prose](skills/prose/SKILL.md) for human-facing writing. You can also use Prose directly to edit a draft.

Use [Technical writing](skills/technical-writing/SKILL.md) with Bee or on its own to write or check a runbook, specification or guide.

## Compare alternatives

[Pollinate](skills/pollinate/SKILL.md) gives independent agents the same brief, compares their work and verifies the combined result. Try it on a design, an implementation or a piece of writing. See the [setup and examples](skills/README.md).

## Create a verifier

Run [create-verifier](skills/create-verifier/SKILL.md) in a project you can run locally. It writes a project skill with the commands and observations a fresh agent needs to check the app. It tries one journey before handing it over.

From the project root, set `BEESTACK` to the absolute path of your BeeStack checkout. On systems with symbolic links, use the commands for your host. Check for an existing installation first. Start a fresh session afterwards.

**Claude Code**

```sh
mkdir -p .claude/skills
ln -s "$BEESTACK/skills/create-verifier" .claude/skills/
```

Run `/create-verifier`.

**Codex**

```sh
mkdir -p .agents/skills
ln -s "$BEESTACK/skills/create-verifier" .agents/skills/
```

Run `$create-verifier`.

If you use both, install both links. Keep these machine-specific links local. You can also copy the entire skill folder to each destination instead of linking it.

For example, ask the agent to create a verifier for a lending library and prove that borrowing the same book twice leaves a single loan. Review the generated files before committing them. A future session can use the [project verifier](skills/create-verifier/references/feature-map-example/verifier.md) without BeeStack installed.

## Verify changes to BeeStack

Run the [PR checks](evals/engineering/README.md#run-beestacks-pr-checks) locally before publication. The verify job also runs on PRs including stack targets and retargets, and on pushes to main. Check the hosted result on the current base and head separately.

Use the [factory comparison](evals/factory/README.md) to assess behaviour and effort on matched inputs.
