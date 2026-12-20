---
type: epic
title: "Every dispatch session opens on the shared codegraph index (spec-pyforge-marshal CAP-282)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-282, MARSHL-REQ-229]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every dispatch session opens on the shared codegraph index (spec-pyforge-marshal MARSHL-CAP-282)

## Description

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's direction of that day: caveman,
headroom and codegraph must be installed, working and in use before the next fleet drain. Two of the three already are:
`wire` (headroom) and `output` (caveman) are applied on every claude dispatch. `structure-graph` (codegraph) is enabled
for every station by policy (Epic 55) but is never realized on the dispatch path. The shape is Story 28.31's own
recommendation, share one repo-level index; its follow-on draft was never minted (`DW-FU-28-31-1`). A new epic because
Epic 28 and Epic 55 are `done` (a done key never moves). **HARD boundaries:**
- A dispatch is never blocked by this layer; an unavailable instrument degrades with a named WARN.
- The primary checkout is read, never written (Story 64.1). `marshal context bootstrap` builds its base index, not
  dispatch.
- `.codegraph/` stays gitignored, and no index is committed.
- No harness or skill change: `bmad-build-auto`'s step 01 already reads a worktree index (Story 28.33).

The story is a `fix`: the layer and its policy switch shipped; this realizes what the policy already declares.

## Outcome

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's direction of that day: caveman, headroom and codegraph must be installed, working and in use before the next fleet drain.

## Requirements

- MARSHL-CAP-282: every dispatch session opens on the shared codegraph index
- MARSHL-REQ-229 (FR-229): Marshal shall open every dispatch session on the shared codegraph index ← MARSHL-CAP-282

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-282 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 77` (ledger key `epic-77`: done).
