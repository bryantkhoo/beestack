# BeeStack architecture

An agent host loads a skill. The skill reads the product’s instructions and gives a worker a bounded task. The worker produces a candidate revision. A verifier uses the product’s own tools to check that revision against the approved outcome. Delivery controls decide whether the result can advance.

```mermaid
flowchart TD
    A["Approved outcome and scope"] --> L["Lead agent"]
    S["Skill procedure"] --> L
    L --> W["Worker in isolated checkout"]
    P["Product types and commands"] --> W
    W --> R["Candidate revision"]
    A --> V["Verifier"]
    R --> V
    H["Product verification harness"] --> V
    V --> E{"Evidence for this revision?"}
    E -->|Defect| W
    E -->|Missing or stale| B["Hold affected action"]
    E -->|Pass| G["Protected checks and grants"]
    G -->|Allowed| D["Deliver and observe"]
    G -->|Denied| B
```

## Where the constraints live

| Component | Owns | What it can constrain |
| --- | --- | --- |
| Shared skill | Trigger, prerequisites, procedure, required observations, exit conditions | Which steps an agent should take and when to stop |
| Product repository | Types, constructors, public interfaces, fixtures, commands and tests | Which states the code can express and which mistakes fail a check |
| Agent host | Instruction loading, worker context, available tools and isolation | What the agent can see or do in a particular run |
| Tracker and version control | Approved outcome, dependencies, ownership, revisions and evidence links | Which work is ready and which candidate was checked |
| Delivery system | Protected checks, credentials, publication and recovery policy | Which actions may proceed independently of what an agent claims |

The lead and worker can be the same agent for a small change. A check that requires independence must run outside the builder’s judgement. If the host cannot provide an independent review, that requirement remains open.

## A narrow path through one change

**Outcome.** After a reconnect, a player receives their own hand and public state. No opponent’s concealed tile identity may reach their client.

1. **Bind the task.** The lead identifies the approved contract, allowed edits, owner, baseline revision and permitted actions. A change to scoring is unrelated. A request to weaken the privacy rule goes back to the owner.
2. **Locate the project path.** Read the local verification guide. Start an isolated match with two known hands. Confirm the running build and both sessions before testing. A missing second client leaves the check incomplete.
3. **Constrain the implementation.** The reconnect handler should send a viewer-specific representation. Its encoder takes that representation as input. The server’s complete match state cannot be passed directly. Keep the decision about which values are visible in one place.
4. **Challenge the check.** In a disposable fixture, send both hands and hide the opponent’s tiles in the interface. The screenshot looks right. The check must fail because the receiving client got private values. Then try an implementation that omits the opponent’s identities entirely. The check must also verify that the returning player gets their own hand and the correct public count.
5. **Verify the candidate.** A fresh evaluator starts from the contract on consequential changes. It reconnects each client in turn and checks the actual messages against known fixture values. It checks the visible hands as well. A second screenshot of the same session cannot establish isolation.
6. **Return evidence.** Record the revision, build identity, fixture, command, expected and actual observations, gaps and a link to sanitised evidence. Clean up the fixture. A changed candidate needs fresh evidence for the affected claims.

A narrower interface rules out one way to make a mistake. An incorrect projection can still put the wrong values in the right shape. The independent observation catches that failure.

## What the project must provide

Bootstrap finds or builds one real path through the application, including a failure case. The owner chooses the outcome and constraints. The agent chooses the implementation sequence. A fresh session should be able to follow the guide without the original chat.

| Local operation | Required result |
| --- | --- |
| Start | A usable, isolated instance with known state |
| Check readiness | Correct build, access and fixtures, checked without changing them |
| Exercise | Reproducible user actions through the relevant public interface |
| Observe | The visible result and the authoritative effect that could disagree with it |
| Reset | Evidence retained, test state removed, rerun possible |

Keep the repeatable assertion in a test, the journey in the project’s feature map and the actual run in the change record. When the guide and product disagree, compare both with the approved contract before changing either.

## How instructions reach a worker

- **Personal instructions** carry communication preferences across sessions. They convey no engineering permissions.
- **Project instructions** identify the adopted toolkit revision, local constraints and commands. Products can upgrade independently.
- **A skill** starts with a short procedure. Call another skill when it owns a distinct decision. Point to a reference when the agent only needs a fact. Put repeatable calculations in code.
- **A worker brief** carries the goal, scope, paths to the contract and project guide, required proof, permitted actions and stop conditions. A fresh worker may lack the lead’s conversation.
- **A handoff** points to the current branch, last verified revision, remaining uncertainty and next safe action. The successor checks the actual state and current grant before resuming.

Keep the procedure portable. Adapt discovery, explicit invocation and delegation to each host. Test direct calls, natural requests and near misses separately. A file on disk has no effect until it is loaded.

## Delivery and recovery

A failing observation returns a concrete defect to the worker. A missing fixture, skipped required check or stale build holds the affected action. Continue independent work. If another attempt produces no new evidence, leave the reproduction and the specific blocker for the next owner.

Publishing, merging and deploying each require authority. When merging deploys automatically, both consequences must be covered. A candidate cannot approve a change to its own protected checks. Review changes to the gate separately.

After delivery, observe the affected journey. Use a rehearsed recovery only within the existing grant and verify recovery afterwards. A code reversal may leave data changed.

[Philosophy](PHILOSOPHY.md) · [Experiments](ROADMAP.md)
