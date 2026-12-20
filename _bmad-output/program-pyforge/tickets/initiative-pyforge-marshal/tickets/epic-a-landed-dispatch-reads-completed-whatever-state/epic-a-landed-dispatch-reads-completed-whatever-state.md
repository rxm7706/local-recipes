---
type: epic
title: "A landed dispatch reads completed whatever state the primary checkout is in (spec-pyforge-marshal CAP-276)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-276, MARSHL-REQ-222]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landed dispatch reads completed whatever state the primary checkout is in (spec-pyforge-marshal MARSHL-CAP-276)

## Description

Minted 2026-09-28 from the station Dream's 2026-09-19 (the third drain) entry, item (2): every successful land read
`stopped_externally` / `external-operator-stop`. It was closed as a side effect of Story 51.9 (merge `df813208e9`), whose
finalize fast-forwards the primary checkout's `main`, so the supervisor's post-land read of local `main` sees the merge. The
verdict still rests on that fast-forward, which finalize skips for a dirty primary or one not at `main`'s own tip, and the
supervisor's re-resolution after its own land never reads the landing it has just journaled. Probed 2026-09-28: a land
journaled `landed` with local `main` behind still writes `stopped_externally`. A new epic because Epic 51 is `done`. **HARD
boundaries:** the repository facts keep git as their authority, so `gather_dispatch_git_facts`, its local-`main` base and the
completion's recorded `story_merged_on_main` / `branch_merged` are unchanged; only the process verdict reads the journal. A
land that was refused or not `ok` resolves exactly as today, and historical completions are not rewritten.

## Outcome

Minted 2026-09-28 from the station Dream's 2026-09-19 (the third drain) entry, item (2): every successful land read `stopped_externally` / `external-operator-stop`.

## Requirements

- MARSHL-CAP-276: a landed dispatch reads completed even when the primary checkout cannot be fast-forwarded
- MARSHL-REQ-222 (FR-222): The dispatch supervisor shall report a landed dispatch as completed even when the primary checkout cannot be fast-forwarded ← MARSHL-CAP-276

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-276 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 67` (ledger key `epic-67`: done).
