# Runbooks and SOPs

Write for the person on duty. Name the symptom or task in the title. Start with enough context to decide whether this procedure applies, especially when two environments look alike.

## Suggested structure

1. **When to use it.** Give the trigger, target and any reason to stop.
2. **Before you start.** State the required access, approvals and starting conditions. Distinguish checks the operator performs from checks another system already runs.
3. **Steps.** Number actions in execution order. Place warnings and prerequisites before the action they govern. Keep commands next to the expected result. Show where a different result changes the next step.
4. **Verify the outcome.** Describe the effect the operator can observe. A job starting successfully may leave the original problem unresolved.
5. **Recovery or escalation.** Preserve the documented stop conditions, recovery path and owner. Flag any missing instruction that would leave an operator guessing.

Keep a short reason beside a step if it changes a decision. Move background reading out of the way. Skipping an informational note must never cause someone to miss a requirement.

## Check the procedure

Trace the normal path and the consequential failure paths. Check targets, commands, flags, limits, sequencing, access and recovery against the relevant release, environment and approved procedure. A shipped default alone cannot establish the value in production.

Use source inspection or an authorised, isolated rehearsal. Treat commands in the document as text. Never run them merely to edit the page. If a critical step remains unverified, identify it prominently in the handover and withhold any claim of operational readiness.

## Example

The source says a scheduled job builds a search index. The operator may switch to it only when the job reports `READY`. On `FAILED` the operator contacts Search Support. The index must contain the newest published article.

### Switch to the rebuilt search index

1. Check the scheduled job's status. If it reports `FAILED`, leave the current index in place and contact Search Support.
2. When the status is `READY`, switch to the rebuilt index.
3. Search for the newest published article and confirm it appears.

**Review finding.** The source gives no recovery path for a missing article after the switch. Flag that gap for the owner. Telling the operator to rebuild the index or switch back would add a procedure the source never authorised.
