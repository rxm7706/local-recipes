---
name: "when-two-lanes-rewrite-the-same-function-land-them-through-o"
description: "When two lanes rewrite one function, land them through one landing session that keeps both Stories' tests"
metadata:
  type: feedback
---

When two lanes rewrite the same function, land them through one landing session that merges both and keeps both Stories' tests, never through a hand resolve of the second lane's conflict.

**Why:** a hand resolve keeps one lane's version of the function and drops the other's behaviour; the dropped Story's tests are the only thing that shows it, and a resolve that drops them too hides it.

**How to apply:** merge the second lane into a branch that already holds the first, run both Stories' tests on the merged function, and fix it there until both pass.

Enforcement: prose — this record
