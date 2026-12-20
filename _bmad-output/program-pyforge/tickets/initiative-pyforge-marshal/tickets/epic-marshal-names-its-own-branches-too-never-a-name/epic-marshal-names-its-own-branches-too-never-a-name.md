---
type: epic
title: "Marshal names its own branches too, never a name a tag can wear (spec-pyforge-marshal CAP-271)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-271, MARSHL-REQ-217]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal names its own branches too, never a name a tag can wear (spec-pyforge-marshal MARSHL-CAP-271)

## Description

Minted 2026-09-27 (late) from the station Dream's entry of the same name: Story 60.1's second review found that a tag named
`main` stands in for the local branch `main`, and marshal still hands git its local branches by short name. A new epic because
Epic 60 is `done`. **HARD boundaries:** no behaviour change when no tag shadows a branch; arguments git reads as a branch name
(`branch -D`, attaching an existing branch to a worktree, `<branch>@{upstream}`) stay bare; one helper in `core/refs.py`.

## Outcome

Minted 2026-09-27 (late) from the station Dream's entry of the same name: Story 60.1's second review found that a tag named `main` stands in for the local branch `main`, and marshal still hands git its local branches by short name.

## Requirements

- MARSHL-CAP-271: every local-branch read names the full ref
- MARSHL-REQ-217 (FR-217): Marshal shall name every local branch that it hands to git to read as `refs/heads/<branch>` ← MARSHL-CAP-271

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-271 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 61` (ledger key `epic-61`: done).
