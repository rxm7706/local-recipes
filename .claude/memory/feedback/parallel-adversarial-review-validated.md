---
name: "parallel-adversarial-review-validated"
description: "Review every non-trivial diff with two independent adversarial reviewers given only the diff, before patching"
metadata:
  type: feedback
---

Run two independent adversarial reviews of every story- or PR-sized diff before patching: one hunting for defects, one for edge cases. Each gets only the diff and a short scenario, never the other's findings or the implementer's summary.

**Why:** in pyforge-marshal Epic 4 (2026-08-06), in 6 of 10 stories both reviewers converged on the same most severe finding with no coordination, and each was a real safety or correctness bug (a merge mutating the operator's shared checkout, a bypassable acknowledgement gate, a PID-reuse collision, a `force` flag inverted so `--execute` silently did nothing). Neither the implementer nor the test suite caught them.

**How to apply:** treat it as part of the merge bar, not optional overhead. Triage the findings (patch now, ordered by severity; defer the rest to the station's deferred-work ledger), then re-run the verification after patching. Implementation and review stay separate (AGENTS.md § Behavioural guidelines).
