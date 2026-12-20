---
type: epic
title: "The hygiene sweep generalizes, and staleness surfaces itself"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The hygiene sweep generalizes, and staleness surfaces itself

## Description

> **QUEUED, NOT CLEARED TO DISPATCH, 2026-08-15 (operator, in-session).** Decomposes
> DOCTOR-CAP-8..10. Unlike Epic 8, these capabilities are **less grounded**: DOCTOR-CAP-8/9 generalize a
> one-off `bmad-output-hygiene` sweep run by hand for `pyforge-warden` only (2026-08-14/15)
> whose finding classes were never formally defined. Testable as stated, under-specified for
> implementation. **Story 9.1 is the definition gate — it must land and be read before 9.2/9.3
> dispatch unattended.** Story 9.4 (DOCTOR-CAP-10) is independent, concrete, and may run at any time.

**Value delivered.** The same class of finding gets looked for on every station instead of
whichever one a human happened to audit that night, and the fleet stops needing a human to
notice that a loop-home branch went stale. Both gaps are real and both were found by accident:
warden's hygiene sweep was never generalized to the other seven, and on 2026-08-15 all four
active stations' `loop/pyforge-<slug>` branches were found 55–60 commits behind `origin/main`
— which is how three separate stations independently rediscovered the *same* already-fixed
spec-surface bug before their branches caught up.

## Outcome

> QUEUED, NOT CLEARED TO DISPATCH, 2026-08-15 (operator, in-session).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 9` (ledger key `epic-9`: done).
