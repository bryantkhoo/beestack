---
name: simplicity
description: Decide whether to add complexity, remove it or leave similar code separate.
disable-model-invocation: true
---

# Simplicity

Describe the current requirement and the smallest change that meets it. Before adding a layer, try the existing language and project tools. Identify a concrete cost the new layer removes.

When code looks similar, ask which future correction would have to reach every copy. Give a shared business rule one owner. Let coincidentally similar code evolve separately when its reasons to change differ.

Compare what a maintainer must understand, including configuration, dependencies, control flow and failure recovery. A few extra lines can make an important decision easier to see. Preserve checks and domain constraints when simplifying.

Defer extension points until a real variation or an expensive-to-reverse commitment justifies them. Keep unrelated cleanup outside the change.
