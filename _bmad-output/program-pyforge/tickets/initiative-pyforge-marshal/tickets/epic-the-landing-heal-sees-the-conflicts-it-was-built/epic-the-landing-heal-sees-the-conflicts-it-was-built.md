---
type: epic
title: "The landing heal sees the conflicts it was built to heal (spec-pyforge-marshal CAP-268)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-268, MARSHL-REQ-214]
sources: []
companions: []
after: []
status: done
risk: low
---

# The landing heal sees the conflicts it was built to heal (spec-pyforge-marshal MARSHL-CAP-268)

## Description

Minted 2026-09-27 (evening) from the station Dream's entry of the same name: Story 28.20's heal has never seen a
conflict, because `merge_tree_conflict_paths` parsed a `Merge conflict in <path>` line the legacy three-arg
`git merge-tree` never prints. A new epic because Epic 28 is `done`. **HARD boundaries:** the heal's decisions do not
change, only what it sees; a merge-tree failure is an error, never an empty list; a conflicted merge still never lands.

## Outcome

Minted 2026-09-27 (evening) from the station Dream's entry of the same name: Story 28.20's heal has never seen a conflict, because `merge_tree_conflict_paths` parsed a `Merge conflict in <path>` line the legacy three-arg `git merge-tree` never prints.

## Requirements

- MARSHL-CAP-268: the landing heal sees every merge conflict
- MARSHL-REQ-214 (FR-214): `merge_tree_conflict_paths` shall return git's own conflicted-file list, so the landing heal sees every merge conflict ← MARSHL-CAP-268

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-268 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 58` (ledger key `epic-58`: done).
