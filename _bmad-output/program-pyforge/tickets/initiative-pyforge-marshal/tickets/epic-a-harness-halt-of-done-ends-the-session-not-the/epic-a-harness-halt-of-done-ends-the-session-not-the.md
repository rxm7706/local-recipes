---
type: epic
title: "A harness halt of `done` ends the session, not the review"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-193]
sources: []
companions: []
after: []
status: done
risk: low
---

# A harness halt of `done` ends the session, not the review

## Description

**Heading added 2026-09-14, retroactively.** Stories 29.1-29.2 and their ledger
keys have existed and read `done` since 2026-09-02, but this epic's own `## Epic 29`
heading was never written, so both stories rendered under Epic 28 and the board
counted an epic `epics.md` did not declare. This file's own frontmatter already
recorded the symptom without naming the cause — `storyCount`: *"183 (181 + Epic 29's
two, never counted)"*. Found by `chain-completeness`'s new INV-B epic arm
(doctor DW-CHAIN-COMPLETENESS-7); no story content changed.

**Goal:** FR-193 MARSHL-CAP-169 (`spec-marshal-single-story-dispatch`, Dream addendum
2026-09-02). A harness halt of `done` is the end of the *session*, not the
start of another review. Drain may only MARSHL-CAP-162 land or escalate. Motivating
incidents: steward 41.2 (PR #1017, 27 write-backs, DIRTY) and mason 13.2
(18 write-backs, no PR).

## Outcome

Heading added 2026-09-14, retroactively.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
