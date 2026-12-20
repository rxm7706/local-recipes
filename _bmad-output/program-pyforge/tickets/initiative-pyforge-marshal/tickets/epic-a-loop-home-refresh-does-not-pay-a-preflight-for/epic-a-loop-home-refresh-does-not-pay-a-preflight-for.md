---
type: epic
title: "A loop-home refresh does not pay a preflight for `main`'s own commits (spec-pyforge-marshal CAP-267)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-267, MARSHL-REQ-213]
sources: []
companions: []
after: []
status: done
risk: low
---

# A loop-home refresh does not pay a preflight for `main`'s own commits (spec-pyforge-marshal MARSHL-CAP-267)

## Description

Minted 2026-09-27 from the station Dream's entry of the same name: `marshal refresh` fast-forwarded eight `loop/<slug>`
homes to `origin/main` and each push ran the repo's ~10-minute pre-push preflight (steward MARSHL-CAP-154). Steward's hook-side
"nothing new" skip (Story 68.2) was refused in review -- under pre-commit the hook sees only the first ref of a multi-ref
push -- so the proof moves to the tool that made the push. A new epic because Epic 56 is `done`. **HARD boundaries:**
only a fast-forward `refresh` performed itself counts as proof, and only to `origin/main`; the opt-out is the existing
journaled one, set for that single `git push` process; every other push caller is unchanged.

## Outcome

Minted 2026-09-27 from the station Dream's entry of the same name: `marshal refresh` fast-forwarded eight `loop/<slug>` homes to `origin/main` and each push ran the repo's ~10-minute pre-push preflight (steward MARSHL-CAP-154).

## Requirements

- MARSHL-CAP-267: a loop-home refresh sends its proven fast-forward past the pre-push preflight, journaled
- MARSHL-REQ-213 (FR-213): `refresh` shall send its proven fast-forward of `loop/<slug>` past the pre-push preflight ← MARSHL-CAP-267

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-267 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 57` (ledger key `epic-57`: done).
