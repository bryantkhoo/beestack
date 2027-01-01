# Engineering practice

Read the surrounding code, a real caller and the project’s build and lint configuration. Follow established language idioms and project conventions. For Go changes, read [Go practice](go.md). Use the configured formatter and relevant checks. Keep unrelated reformatting out of the diff.

Use [domain modelling](../../domain-modelling/SKILL.md) when types carry rules. Validate external values at the boundary. Prefer a representation that prevents invalid combinations where it simplifies callers. Preserve wire compatibility and make ownership and failure handling clear.

Trace one user action through input, state change and presentation. Keep decisions with their owner. For example, isolate gesture state from transport retries when they change independently. Test the boundary under delayed responses or interrupted input where relevant.

Document public contracts according to language conventions. Keep comments that explain an invariant, surprising constraint or tradeoff. Preserve directives, licences and required annotations. Remove narration in changed code. Prefer a clear name or an enforced constraint when prose compensates for confusing code. In review, explain the consequence and distinguish a suggestion from a broken contract.

When the same mistake recurs, look for the smallest repeatable safeguard in the existing tests, types, lint or build checks. Within scope, demonstrate that it catches the mistake and accepts a valid case. Otherwise propose it with the evidence and cost. Avoid adding infrastructure for an isolated correction.
