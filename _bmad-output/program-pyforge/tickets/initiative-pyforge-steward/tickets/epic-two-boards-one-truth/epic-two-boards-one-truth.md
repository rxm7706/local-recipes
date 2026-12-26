---
type: epic
title: "Two boards, one truth"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-57, STEWRD-CAP-58, STEWRD-CAP-59, STEWRD-CAP-60, STEWRD-CAP-61]
sources: []
companions: []
after: []
status: done
risk: low
---

# Two boards, one truth

## Description

**Value delivered.** A card moved once shows up on the other board, with no SaaS bridge
and no human re-typing. **Greenfield** — nothing exists today.

**UNBLOCKED 2026-08-10.** Every decision this epic was waiting on is answered and the Spec
carries `open_questions: []`. `Q1`/`Q5` (an **external** board pair, which is what makes this
Steward's at all) resolved 2026-08-08; `Q2`/`Q3`/`Q4` resolved by
`architecture-jira-github-projects-sync-2026-08-09` (`status: final`) — GitHub authoritative
per-field-overridable, serverless transport on a `schedule` trigger with webhook opt-in, and
Mode B's normalized schema with its three-table control plane.

**One thing happened after that and it changes how 8.1 must be built.** Story 8.1 ran, found a
real correctness defect in AD-5's original time-based zero-loop guard, and correctly HALTed
rather than ship it: the sync point was stored as a field *on the item*, so writing it advanced
the same item's `updated_at` past the value just recorded — permanently, not for a tunable
window. AD-5 was amended (PR #390) to a **value comparison against a per-field baseline**, and
**jira:AD-10** was added for the baseline's storage contract and lifecycle. 8.1's frozen
intent-contract was re-issued from that amendment on 2026-08-10. **Never reintroduce a timestamp
comparison on the correctness path** — `updated_at` may only select candidates under
`trigger=schedule`, never decide.

**Audit note (Phase 1 backlog-truth, 2026-08-10 —
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/implementation-readiness-report-2026-08-10/implementation-readiness-report-2026-08-10.md`).** 8.1 landed (PR #397);
verdicts on the rest (post-blind-review): **8.2 and 8.3 STILL-VALID, narrowed** — both
mechanisms landed with 8.1; each story's deliverable is its demonstration test, exactly as the
frozen 8-1 spec sequenced (`spec-8-1-bidirectional-propagation.md:116-120`); 8.2's test must
also cover the non-atomic baseline-refresh failure path (`sync.py:869-880`). A stale Tier-3
`blocked` record for 8.2 predates the AD-5 amendment — clear it at loop-home preflight before
the restart.

**RESPEC resolved (`bmad-agent-po`, 2026-08-13 —
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/sprint-change-proposal-2026-08-13/sprint-change-proposal-2026-08-13.md`).** The original 8.4/8.5
`NEEDS-RESPEC` verdict split into one genuine gap and one false positive. **8.4's batch
premise genuinely had no producer story** — `trigger=schedule`'s candidate enumeration (AD-2/
AD-5, already decided) was never assigned to any story, so a new Story 8.4 below builds it;
the two former 8.4/8.5 shift down to 8.5/8.6. **8.5's "frozen boundary collision" was a
misreading**: Story 8.1's own frozen spec (`spec-8-1-bidirectional-propagation.md:119-121`)
explicitly *names* Story 8.5 (now 8.6) as the table's owner when it defers building one —
there is no boundary to amend, and no architecture change was needed for either fix.

## Outcome

Value delivered.

## Requirements

- STEWRD-CAP-57: bidirectional propagation of status, assignee, and identity link
- STEWRD-CAP-58: zero-loop guarantee
- STEWRD-CAP-59: idempotent update processing
- STEWRD-CAP-60: fail loud, fail alone on broken links
- STEWRD-CAP-61: explicit status-vocabulary translation

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-57, STEWRD-CAP-58, STEWRD-CAP-59, STEWRD-CAP-60, STEWRD-CAP-61 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

