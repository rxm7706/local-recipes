---
type: epic
title: "A landing unions append-only memlogs instead of refusing (spec-pyforge-marshal CAP-283)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-283, MARSHL-REQ-230]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing unions append-only memlogs instead of refusing (spec-pyforge-marshal MARSHL-CAP-283)

## Description

Minted 2026-09-30 from the station Dream's entry of the same name. Four wave-1 landings were refused (MRS-DISP-038)
because the story and `main` had both appended to the same Spec `.memlog.md` files, and each took an operator
hand-landing. MARSHL-CAP-269's heal resolves only the landing project's own ledger. A new epic because Epic 28 and Epic 59
are `done` (a done key never moves). **HARD boundaries:**
- Only `.memlog.md` joins the mechanical set, and only when both sides appended since the merge base.
- Every entry from both sides survives, none twice; nothing is dropped to make a merge clean.
- One unresolvable path aborts the merge with nothing committed or pushed, as MARSHL-CAP-269 already requires.
- No new port method; `merge_ref_resolving` already takes a map of resolutions.

## Outcome

Minted 2026-09-30 from the station Dream's entry of the same name.

## Requirements

- MARSHL-CAP-283: a landing unions append-only memlogs instead of refusing
- MARSHL-REQ-230 (FR-230): WHEN a forge merge fails on append-only memlog conflicts, the landing shall union the memlogs instead of refusing ← MARSHL-CAP-283

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-283 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 78` (ledger key `epic-78`: done).
