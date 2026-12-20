---
name: "your-own-prior-claim-is-not-evidence"
description: "Re-derive your own earlier diagnosis from the source before acting on it, and correct the record when it was wrong"
metadata:
  type: feedback
---

An agent's own earlier claim, once written into a ledger row, a summary or a deferred-work entry, looks like settled fact, and the next step builds on it. Treat it with the same suspicion as an inherited claim.

**Why:** on 2026-09-08 two claims one agent had recorded were both wrong: a Marshal status defect filed as a journal-read failure was in fact a bmad-loop-native run with no `run-launch` event, found only by writing the fix; and an `AD-5` citation called "an exact content match" carried a deliberate "-style" hedge that the "correction" would have erased.

**How to apply:**
- Before acting on a recorded diagnosis, re-derive it from the source; read the underlying file in full, not a summary of it.
- When implementation contradicts a recorded cause, correct the record as well as the code.
- Keep hedge words (`-style`, "roughly", "written blind to"): a hedge is usually load-bearing.
- Say in the commit or PR that it reverses an earlier claim.
