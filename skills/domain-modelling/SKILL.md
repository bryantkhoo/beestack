---
name: domain-modelling
description: Represent domain concepts, invalid states and transitions in the project's own language.
disable-model-invocation: true
---

# Domain modelling

Find the terms used by the people who own the behaviour. Check them against examples, tests and existing code. Surface contradictions that affect the outcome.

State one invariant and give a concrete invalid example. Identify who can create or change the value, including input parsing, storage reads and deserialisation.

Choose a representation that makes the mistake difficult. Distinct identities may deserve separate types. Mutually exclusive states may need a single explicit state. A local check can be enough when there is only one path and the rule stays local.

Protect construction and transitions wherever unchecked data enters. Keep rules involving external state, ownership or concurrency where those facts can be checked. A valid identifier alone cannot establish permission.

Exercise a valid case and the invalid example through the public boundary. Preserve existing wire and storage contracts unless changing them is part of the request.
