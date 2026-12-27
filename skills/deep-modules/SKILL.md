---
name: deep-modules
description: Design an interface around the knowledge its callers can safely forget.
disable-model-invocation: true
---

# Deep modules

Trace a real caller. List the decisions it makes about ordering, validation, state, failure and cleanup. Which decisions would every correct caller have to repeat?

Move those decisions behind a cohesive operation with a clear outcome. Keep choices that genuinely belong to the caller visible, including policy differences and failures the caller can recover from. Use the simplest construct the language provides.

Sketch the call before and after. Count what callers still need to know. A single function with a bag of flags can leave the entire protocol exposed. A package with several operations can hide it well.

Try a plausible change to the hidden rule. Can callers and behavioural tests stay intact? If the new interface only forwards calls or forces unrelated callers to coordinate, reconsider the boundary.
