---
type: epic
title: "Single-story dispatch is a marshal verb, not a session's discipline"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-137, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-170, MARSHL-CAP-275, MARSHL-CAP-286, MARSHL-REQ-193, MARSHL-CAP-164, MARSHL-CAP-168, MARSHL-REQ-233, MARSHL-REQ-221]
sources: []
companions: []
after: []
status: done
risk: low
---

# Single-story dispatch is a marshal verb, not a session's discipline

## Description

**Goal:** FR-193 (sole assignment of this id as of 2026-08-27 — the former Story 19.4
double-cite is re-anchored to FR-132, PRD § 18.1): decomposes
`spec-marshal-single-story-dispatch`'s CAP-1..8 (Spec landed 2026-08-21 from
`docs/dreams/marshal-single-story-dispatch.md`; the 2026-08-21 pass covered MARSHL-CAP-159..6 —
MARSHL-CAP-166 decomposed 2026-08-27 as Story 22.7, MARSHL-CAP-165 added and decomposed 2026-08-27 as
Story 22.8 after the live cursor-auth dispatch failure). The fastest story-landing
pattern the factory has run — one story per fresh worktree-isolated `bmad-dev-auto` session (the retired 6.x name of `bmad-build-auto`, as run),
real-completion await, independent verification, PR landing; validated at N=22 on 2026-08-21
— exists only as an interactive session's hand ritual. This epic makes it a governed marshal
launch mode. **HARD boundary carried from the Spec:** PRD Q-1 (§5.3 wrap-and-supervise) is
not revised — dispatch is a sibling mode beside `factory spin`/`resume`, never a bmad-loop
replacement, and the dispatched engine (`bmad-dev-auto` — the Spec's recorded wording; the retired 6.x name of `bmad-build-auto`) stays external and unmodified.
Composition, not reimplementation: Epic 1 provisioning, Epic 2 gates, Epic 4 landing +
FR-187 subject, Story 4.1/Epic 15 promotion are reused as shipped. Verb naming stays
provisional (`marshal factory dispatch`) pending PRD Q-15 — the Spec binds behavior, not the
name.

## Outcome

Goal: FR-193 (sole assignment of this id as of 2026-08-27 — the former Story 19.4 double-cite is re-anchored to FR-132, PRD § 18.1): decomposes `spec-marshal-single-story-dispatch`'s CAP-1..8 (Spec landed 2026-08-21 from `docs/dreams/marshal-single-story-dispatch.md`; the 2026-08-21 pass covered MARSHL-CAP-159..6 — MARSHL-CAP-166 decomposed 2026-08-27 as Story 22.7, MARSHL-CAP-165 added and decomposed 2026-08-27 as Story 22.8 after the live cursor-auth dispatch failure).

## Requirements

- MARSHL-CAP-137: Mechanical land-conflict union + local-clean when DIRTY
- MARSHL-CAP-161: a session's self-report is input to verification, never the verdict
- MARSHL-CAP-162: dispatch lands through existing landing machinery, never a second path
- MARSHL-CAP-170: a diff that touches `src/platform/` also needs the platform-wide check
- MARSHL-CAP-275: a follow-up review a landed story recommends is carried into the deferred-work ledger, never dropped
- MARSHL-CAP-286: a verification refusal goes back to the session that wrote the change for one fix turn
- MARSHL-REQ-193 (FR-193): Marshal shall dispatch a single story through a marshal verb, not through a session's discipline ← MARSHL-CAP-159, MARSHL-CAP-160, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-163, MARSHL-CAP-164, MARSHL-CAP-166
- MARSHL-CAP-164: The dispatched run shall survive its operator, detached by default, with its own journal and an attach and resume path
- MARSHL-CAP-168: Marshal shall provide station-scoped and sequence-scoped dispatch, handed as an override to the per-station ordered-backlog reader, not a second campaign implementation
- MARSHL-REQ-233 (FR-233): Dispatch shall send a verification refusal back to the session that wrote the change for one fix turn, behind `pyforge.marshal.verify_fix_loop` ← MARSHL-CAP-286
- MARSHL-REQ-221 (FR-221): `dispatch_land_finalize` shall carry the follow-up review that a landed story recommends into the deferred-work ledger ← MARSHL-CAP-275

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-137, MARSHL-CAP-161, MARSHL-CAP-162, MARSHL-CAP-170, MARSHL-CAP-275, MARSHL-CAP-286 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 22` (ledger key `epic-22`: done).
