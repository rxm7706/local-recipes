---
type: epic
title: "The shared test kit's branch guards diff against the remote (spec-pyforge-marshal CAP-272)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-272, MARSHL-REQ-218]
sources: []
companions: []
after: []
status: done
risk: low
---

# The shared test kit's branch guards diff against the remote (spec-pyforge-marshal MARSHL-CAP-272)

## Description

Minted 2026-09-27 (late) from the station Dream's entry of the same name: doctor Story 31.1's review found that
`pyforge-testing-kit` — seeded by marshal, imported by every station's "this branch does not add X" meta tests — defaults
its branch guards to the short name `origin/main` (`DW-marshal-testing-kit-short-origin-main-2026-09-27`). A new epic
because Epic 61 is `done`. **HARD boundaries:** no caller changes; the kit stays a leaf importing no station; the kit's
charter (`spec-pyforge-testing-charter`) co-governs the surface.

## Outcome

Minted 2026-09-27 (late) from the station Dream's entry of the same name: doctor Story 31.1's review found that `pyforge-testing-kit` — seeded by marshal, imported by every station's "this branch does not add X" meta tests — defaults its branch guards to the short name `origin/main` (`DW-marshal-testing-kit-short-origin-main-2026-09-27`).

## Requirements

- MARSHL-CAP-272: the shared test kit's branch guards diff against the remote
- MARSHL-REQ-218 (FR-218): `branch_diff_guard` shall default to `refs/remotes/origin/main`, so the shared test kit's branch guards diff against the remote ← MARSHL-CAP-272

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-272 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 62` (ledger key `epic-62`: done).
