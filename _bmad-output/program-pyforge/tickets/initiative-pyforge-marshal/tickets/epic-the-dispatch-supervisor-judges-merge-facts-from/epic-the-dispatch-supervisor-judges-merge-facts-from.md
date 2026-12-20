---
type: epic
title: "The dispatch supervisor judges merge facts from origin/main (spec-pyforge-marshal CAP-280)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-280, MARSHL-REQ-227]
sources: []
companions: []
after: []
status: done
risk: low
---

# The dispatch supervisor judges merge facts from origin/main (spec-pyforge-marshal MARSHL-CAP-280)

## Description

Minted 2026-09-28 (evening) from the station Dream's entry of the same name. `gather_dispatch_git_facts` diffs from `origin/main`
and reads each candidate spec's status at `origin/main`, but asks `is_branch_merged(…, into="main")` and reads the merge subjects
from `refs/heads/main`. Local `main` moves only when finalize can fast-forward the primary checkout (Story 51.9), so a story merged
by another route reads unmerged: the supervisor tries to land it again and counts it stuck. MARSHL-CAP-276 (Story 67.1) works around it
for the post-land verdict only. A new epic because Epic 67 is `backlog` with its own one story and a different CAP. **HARD
boundaries:** the landing journal still decides first (MARSHL-CAP-276); an unreadable `origin/main` is a failed gather, never a merged
story; `is_branch_merged`'s branch-name form stays for `cli/retire.py` and `cli/init.py`. **Widened 2026-09-28 (operator
ruling):** `dispatch land`'s ALREADY_LANDED check (`dispatch_land.py:687`) read its merge subjects from `refs/heads/main` too; it
moves to `origin/main` in the same story, so every merge fact the dispatch path judges comes from one ref.

## Outcome

Minted 2026-09-28 (evening) from the station Dream's entry of the same name.

## Requirements

- MARSHL-CAP-280: the dispatch supervisor judges merge facts from origin/main, never local main
- MARSHL-REQ-227 (FR-227): `gather_dispatch_git_facts` shall read `branch_merged` and `story_merged_on_main` from `origin/main` ← MARSHL-CAP-280

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-280 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 72` (ledger key `epic-72`: done).
