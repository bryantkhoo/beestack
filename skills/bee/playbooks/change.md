# Make one code change

Reuse the agreed outcome, constraints and any current evidence from planning. Follow Bee's design guidance for open decisions.

## Before editing or dispatching

Apply [Prove it works](../../prove-it-works/SKILL.md) before implementation or dispatch. It defines the evidence required for defects, ordinary features and critical invariants. Identify who can run the check, where and with which inputs.

For each task, match its required observation to a demonstrated capability on the relevant setup. Reuse current evidence when it applies. Record the specific action and expected effect in the brief. If the capability is missing, establish and exercise it within scope before assigning dependent implementation. Keep independent work moving. For a first runnable path, use the limited exception in Prove it works.

For example, a two-client join check can support a player name change. Reconnection also needs a way to interrupt a connection and inspect the original seat after rejoining. Establish that capability before delegating the reconnect feature. The feature itself need not already work.

- For a defect with an inexpensive regression test, write or reuse it and confirm it fails for the expected reason before fixing the code.
- For a refactor, capture the behaviour to preserve through the public interface. For example, check which orders appear in an export and in what order. If the baseline conflicts with the requirement, separate the defect from the refactor.

Establish who owns each edit before dispatch. Keep coupled changes with one owner. Use Bee's coordination guidance for independent work.

## Implement and verify

Make the smallest change that meets the requirement. If the requirement exposes a design limitation, reconsider the boundary with that requirement in mind. Trace callers and change them incrementally. Leave unrelated cleanup alone. Revise reversible choices when evidence warrants it and explain why. Pause only affected work for a missing product decision or permission.

For [Bee's integrated check](../SKILL.md#verify-the-integrated-result), rerun the reproduction, compare the preserved behaviour or exercise the new behaviour as appropriate. Return to Bee for review, delivery and reporting. If review leads to edits, repeat the affected checks and review the updated candidate.
