---
type: epic
title: "An archive only for work that has not landed (spec-pyforge-steward CAP-157)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-155, STEWRD-CAP-157]
sources: []
companions: []
after: []
status: done
risk: low
---

# An archive only for work that has not landed (spec-pyforge-steward STEWRD-CAP-157)

## Description

Minted 2026-09-27 (evening) from the station Dream's entry of the same name, after the operator deleted the 25 archives a
deep audit proved held nothing `main` lacked. A new epic because Epic 68 is `done`. **HARD boundaries:** the proof is
git's own — a clean `status` and HEAD an ancestor of the source — never a guess; anything unproven still archives
(archive-not-delete, STEWRD-CAP-155); the note names the git-ignored paths it does not keep.

## Outcome

Minted 2026-09-27 (evening) from the station Dream's entry of the same name, after the operator deleted the 25 archives a deep audit proved held nothing `main` lacked.

## Requirements

- STEWRD-CAP-155: `workspace clean` archives the work, never the environments, and one undecidable record never stops the sweep
- STEWRD-CAP-157: `workspace clean` keeps a note, not a tarball, for a worktree already on its source

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-155, STEWRD-CAP-157 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 69` (ledger key `epic-69`: done).
