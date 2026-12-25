---
name: "prove-row-per-hunk-asks-a-test-to-fail-for-every-hunk-of-the"
description: "Split a row's fix into three commits: new helpers first, then the fix, then the clean-up"
metadata:
  type: feedback
---

prove-row --per-hunk asks a test to fail for every hunk of the commit that fixes a deferral row, so a hunk no test can notice (a variable the fix left unused, one expression now shared through a helper, a shortened body) makes the row unproved although the fix is right. Split the work: (1) a commit that only adds module-level helpers, which the prover reads as prepared; a method added to a class is not accepted there, so it belongs in the fix; (2) the fix with its tests and the row's fixed: line, holding only hunks a test pins; (3) a commit that changes no behaviour and removes what the fix left over. In step 2 leave the old code whole rather than half removed, because the commit hook's ruff refuses a variable that is assigned and never read (F841). A real change of behaviour never goes in step 3: a review found one there on 2026-12-25, in atlas Story 10.9, and no test held it. That Story's branch was rebuilt twice for this.

Enforcement: detector — hunk-survival
