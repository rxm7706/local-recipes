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

Nothing a dispatch launches reads that marker: the session runs in its own fresh worktree with `BMAD_ACTIVE_PROJECT`
pinned, and every launcher path is physical. A new epic because Epic 63 is `done` (Story 33.9, which put
`verify_scope` at the dispatch boundary, closed with Epic 33).

## Outcome


## Requirements

- MARSHL-CAP-273: a dispatch carries its own scope, never the shared marker
- MARSHL-REQ-219 (FR-219): `marshal factory dispatch` and every `factory drain` cycle shall carry their own scope and never read the primary checkout's shared marker ← MARSHL-CAP-273
- MARSHL-REQ-40 (FR-190): Marshal shall resolve each write to the slug the caller asked for, using one shared `verify_scope` primitive ← MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-77

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-273 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

