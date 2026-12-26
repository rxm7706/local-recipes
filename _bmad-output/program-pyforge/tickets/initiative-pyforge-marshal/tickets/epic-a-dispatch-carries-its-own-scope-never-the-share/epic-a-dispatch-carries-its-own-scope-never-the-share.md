---
type: epic
title: "A dispatch carries its own scope, never the shared marker (spec-pyforge-marshal CAP-273)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-273, MARSHL-REQ-219, MARSHL-REQ-40]
sources: []
companions: []
after: []
status: done
risk: low
---

# A dispatch carries its own scope, never the shared marker (spec-pyforge-marshal MARSHL-CAP-273)

## Description

Minted 2026-09-27 (late night) from the station Dream's 2026-09-25 seed: `marshal factory dispatch pyforge-marshal
46.9` was refused `MRS-DISP-041` while pyforge-steward held the primary checkout's shared marker and both links, and
on 2026-09-27 the marker still named pyforge-steward, so only one station was dispatchable at a time.
Nothing a dispatch launches reads that marker: the session runs in its own fresh worktree with `BMAD_ACTIVE_PROJECT`
pinned, and every launcher path is physical. A new epic because Epic 63 is `done` (Story 33.9, which put
`verify_scope` at the dispatch boundary, closed with Epic 33). **HARD boundaries:** no write can land in the
wrong project, and a contradiction still refuses `MRS-DISP-041`.

## Outcome

Minted 2026-09-27 (late night) from the station Dream's 2026-09-25 seed: `marshal factory dispatch pyforge-marshal 46.9` was refused `MRS-DISP-041` while pyforge-steward held the primary checkout's shared marker and both links, and on 2026-09-27 the marker still named pyforge-steward, so only one station was dispatchable at a time.

## Requirements

- MARSHL-CAP-273: a dispatch carries its own scope
- MARSHL-REQ-219 (FR-219): `marshal factory dispatch` and every `factory drain` cycle shall carry their own scope, the station the command names ← MARSHL-CAP-273
- MARSHL-REQ-40 (FR-190): Marshal shall resolve each write to the slug the caller asked for, and refuse a link that names another ← MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-77

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-273 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
