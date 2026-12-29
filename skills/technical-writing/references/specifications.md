# Specifications

Give the person reviewing the feature and the agent implementing it the same specification. Lead with the outcome and the reason it matters. Let readers reach the precise rules and examples without reading a design history.

## Suggested structure

- **Intent and scope.** Who has the problem? What changes for them? What stays the same?
- **Behaviour.** Name the actor, condition and observable result. Distinguish requirements from options. Use the project's terms consistently.
- **Acceptance examples.** Pick a case that would expose a plausible wrong implementation. Include boundaries, retries or failures when they change the outcome.
- **Constraints and open decisions.** Include technical choices that are already settled or required. Leave other implementation details to the implementer. State which work each open question affects.

Check the examples against the agreed rules. If two reasonable implementations could produce different results, make that difference concrete. Look for a decision in the project before asking. Keep a proposed change distinct from a description of the current release.

## Example

### Rejoin a ranked game

Players should be able to rejoin after a brief outage without gaining extra time to play.

The server reserves the seat for the disconnected player for 60 seconds. The turn clock keeps running. When the player rejoins, the server rejects moves from the previous connection.

| Starting with 10 seconds left on the turn | Expected result |
| --- | --- |
| Rejoin after 5 seconds | The player has 5 seconds left to act. |
| Rejoin after 15 seconds | The player recovers the seat. The original turn has expired. |
| Rejoin after 5 seconds. Immediately submit a legal move from the old connection, then the same move from the new one. | The server rejects the first attempt and accepts the second before the turn expires. |

**Open decision.** Does a request arriving exactly 60 seconds after disconnection qualify? This affects the cutoff check and its boundary test.
