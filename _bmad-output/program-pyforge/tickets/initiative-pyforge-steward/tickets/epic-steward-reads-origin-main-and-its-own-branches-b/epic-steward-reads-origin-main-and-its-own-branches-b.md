---
type: epic
title: "Steward reads `origin/main` and its own branches by their full refs (spec-pyforge-steward CAP-158)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-107, STEWRD-CAP-158]
sources: []
companions: []
after: []
status: done
risk: low
---

# Steward reads `origin/main` and its own branches by their full refs (spec-pyforge-steward STEWRD-CAP-158)

## Description

Minted 2026-09-27 (night) from the station Dream's entry of the same name. A new epic because Epic 69 is `done`. Probed on
the old code: a local branch or tag named `origin/main` at an unmerged workspace's tip made `clean --merged-only` archive
the worktree and delete its branch. **HARD boundaries:** recorded sources stay as written (old bookkeeping reads
correctly); the platform guard imports no `pyforge.*` (`pap:AD-2`); anything `clean` cannot prove still archives (STEWRD-CAP-155).

## Outcome

Minted 2026-09-27 (night) from the station Dream's entry of the same name.

## Requirements

- STEWRD-CAP-107: `workspace clean` removes merged worktrees, archived rather than deleted
- STEWRD-CAP-158: steward reads `origin/main` and its own branches by their full refs

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-107, STEWRD-CAP-158 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 70` (ledger key `epic-70`: done).
