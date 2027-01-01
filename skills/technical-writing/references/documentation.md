# Technical documentation

Choose the structure by what the reader came to do. A page can serve a second purpose when it helps the reader make progress. Link longer detours from the point where they become useful.

| Reader's goal | Suggested structure |
| --- | --- |
| Learn by doing | Name what they'll build. Start from a known state, give a short path to a visible result and let them try a variation. |
| Complete a task | Start with the goal and prerequisites. Give the shortest reliable steps, branches that matter and a way to check the result. |
| Look something up | Put the exact name first. Group related inputs, units, defaults, outputs and errors for easy comparison. |
| Understand a mechanism | Start where the reader's knowledge ends. Walk through one case, explain why it behaves that way and show where the explanation stops applying. |

Use the project's spelling for APIs, flags and UI labels. Keep sample inputs consistent with the outputs. Check examples against the relevant version using the project's own tools where safe. Distinguish illustrative output from an observed result.

## Technical specifications

Link the product requirement when shareable or state it here. Explain what the capability guarantees and why. Describe the relevant interfaces, data model, state transitions and invariants. Explain consequential design choices and tradeoffs or link the relevant architecture section.

Trace one input or user action through the responsible component to an observable result. Include the boundaries that change the outcome, such as access rules, ordering, units, retry behaviour, failure recovery or compatibility with stored data. For an interaction, describe the required states and what must remain visible or reachable.

Use the authoritative schema for field definitions and explain guarantees it cannot express. Link a reproducible example or test that distinguishes the guarantee from a plausible failure. Keep examples safe for the intended audience. Verify the example on the target revision and flag any gaps.

## Example

Suppose an order lookup by request key shows the order ID and completion time. For ten minutes after completion, a retry with the same key and payload returns the original receipt.

### Retry an order after a timeout

1. Look up the order using its request key. Stop if you can't confirm that it completed less than ten minutes ago.
2. Within that window, resend the request with the original key and payload.
3. Check that the order ID on the receipt matches the ID from the lookup.

### Why a retry can return an existing receipt

The service saved the order, but the connection dropped before the receipt reached the app. The app only saw a timeout. Two minutes later, the app sent the same request again. The service recognised the key and returned the receipt it had already created.

The lookup matters in the procedure because it tells the reader whether the retry guarantee applies. In the explanation, the lost reply is what makes the timeout understandable.
