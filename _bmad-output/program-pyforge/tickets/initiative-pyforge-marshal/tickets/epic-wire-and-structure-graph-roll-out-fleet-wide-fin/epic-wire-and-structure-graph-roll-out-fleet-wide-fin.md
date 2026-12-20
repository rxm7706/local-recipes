---
type: epic
title: "Wire and structure-graph roll out fleet-wide, finishing 28.32's deferred scope (token-economy CAP-3)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-176]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wire and structure-graph roll out fleet-wide, finishing 28.32's deferred scope (token-economy MARSHL-CAP-3)

## Description

Minted 2026-09-24 from the station Dream's token-economy sub-thread, 2026-09-24 entry. Story 28.32 (done,
fleet rollout) deliberately rolled out only `derived-context`+`output` to all 8 stations, leaving
`wire`+`structure-graph` declared-off pending two named blockers — Story 28.31 (dispatch-worktree
provisioning-cost spike) and Story 28.33 (spin reference wiring). Both shipped (2026-09-10 and
2026-09-20), but nobody returned to finish 28.32's own deferred scope. A new epic because Epic 28 is
`done` (a done key never moves). **HARD boundaries:** deletion, not addition — the 3 declared
`[context.X]` blocks each station carries are byte-identical no-ops against `policy-defaults.toml`'s
own repo-wide default, so the fix removes the override rather than adding the two missing layers by
hand; no production code changes, policy-file text only.

## Outcome

Minted 2026-09-24 from the station Dream's token-economy sub-thread, 2026-09-24 entry.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 55` (ledger key `epic-55`: done).
