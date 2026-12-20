---
type: epic
title: "The warden chain says what the code does (cutover readiness 2026-11-10; spec-pyforge-warden CAP-27, CAP-29; decisions D4 and D6)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-27, WARDEN-CAP-28, WARDEN-CAP-29, WARDEN-REQ-44]
sources: []
companions: []
after: []
status: done
risk: low
---

# The warden chain says what the code does (cutover readiness 2026-11-10; spec-pyforge-warden WARDEN-CAP-27, WARDEN-CAP-29; decisions D4 and D6)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's
rulings of 2026-11-10 ("Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`, Realization log, second
addendum). The read-only audit at main `82a2b18828` found `spec-pyforge-warden` resolving against the tree but not
ready for a rebuild from Frame + Spec: it named none of the nine feature flags, four capabilities read `ready` after
their stories landed, it stated what the code lacks and left out what the code does. The mint re-derived the
capability text: WARDEN-CAP-27 minted for the PR-gate hook book (shipped 2026-08-24), WARDEN-CAP-29 split from WARDEN-CAP-26 as its portal
half by the operator's ruling (`A-only`, expiry steward Story 121.5; WARDEN-CAP-26 keeps the kernel half, `rebuild`),
WARDEN-CAP-5..WARDEN-CAP-7 and WARDEN-CAP-9..WARDEN-CAP-26 amended, WARDEN-CAP-23..WARDEN-CAP-26 moved to shipped, both self-validate passes logged. This epic verifies that text
and writes the rest of the chain: the Constraints, Assumptions and companions (25.1), the package's pointers (25.3),
the deferred-work ledger (25.4), and the PRD, spine, brief and epics with the chain's close (25.2, last). Decisions D4
(a marker moves with its landing) and D6 (the Python floor is 3.14) of the 2026-11-10 cutover readiness plan. The
rulings answer the station's six questions: the schema stays 1.1.0; the bundled-data age Constraint narrows to the LTS
registry; `--deterministic` stays reserved and the SBOM stays volatile; WARDEN-CAP-13..WARDEN-CAP-15 are `A-only`, expiry steward
Story 44.8; `spec-pyforge-warden` does not co-govern `django-warden`.
**HARD boundaries:**
- No product code changes and no flag is added (the operator's ruling, item 5); each piece left unbuilt is a
  deferred-work row.
- `SPEC.md` is never hand-edited: memlog entry, then the anchor-asserting script render, both self-validate passes
  logged.
- No story appends a `Surface reconcile` line to another Spec's memlog or runs `spec_surface_check.py
  --write-baseline`: Story 25.2 writes warden's reconcile event, and doctor Story 58.4 runs every scoped stamp once,
  after the last edit.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's rulings of 2026-11-10 ("Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`, Realization log, second addendum).

## Requirements

- WARDEN-CAP-27: the PR-gate hook book: scanners are plugins, and only warden publishes the verdict
- WARDEN-CAP-28: the public contract is one companion, and a test holds the code to it
- WARDEN-CAP-29: the fleet runs from the portal: inventory, per-repo scans and operator-approved proposals
- WARDEN-REQ-44 (FR-44): Warden shall publish the PR-gate hook book ← WARDEN-CAP-27

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-27, WARDEN-CAP-28, WARDEN-CAP-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).
