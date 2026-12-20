---
type: epic
title: "A deck exports as a native, editable .pptx through pptxgenjs-plus (spec-pyforge-herald CAP-57)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-57, HERALD-REQ-43, HERALD-CAP-7]
sources: []
companions: []
after: []
status: done
risk: low
---

# A deck exports as a native, editable .pptx through pptxgenjs-plus (spec-pyforge-herald HERALD-CAP-57)

## Description

Minted 2026-09-28 (night) from the same Dream entry. The operator ruled that `pptxgenjs-plus`
becomes an *additional* export kind, native and editable, beside `marp --pptx` and the python-pptx
fill, and that neither of those retires. Decision D7 is on the Spec memlog, and AD-3 is amended.
Mason's `pptxgenjs-plus-jsx` recipe (mason Story 21.5) is a kinship, not a dependency: it matters
only for JSX-authored decks.

**HARD boundaries:**
- `marp --pptx` and the python-pptx fill do not change, and their outputs stay byte-identical.
- The new output is its own kind, `src/pptx/<slug>-deck-native-<date>.pptx`, and never supersedes
  the Marp export.
- It runs from the Guild env, never `-e local-recipes`.
- The `pixi.toml` change is a hand edit followed by `pixi lock`, because the pre-shell hook refuses
  a live `pixi add`. `environment.yaml` is regenerated in the same PR, and `pyforge-station-tests`
  runs before the push (AGENTS.md checklist item 7).
- No mason file changes.
- The story spec carries the `pyforge.herald.deck_export_native` flag block, and the PR carries
  the `maintenance` label.

## Outcome

Minted 2026-09-28 (night) from the same Dream entry.

## Requirements

- HERALD-CAP-57: a deck exports as a native, editable .pptx through pptxgenjs-plus
- HERALD-REQ-43 (FR-10.6): `herald deck pptx-native` shall render a deck's Marp source into a native, editable `.pptx` with no slide rendered as an image ← HERALD-CAP-57
- HERALD-CAP-7: Herald shall apply one visual language, the Modernist design system, across all PyForge surfaces: decks, dashboards, docs, exports and videos.

## Done when

- Every story of this epic is done and requirements HERALD-CAP-57 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 32` (ledger key `epic-32`: done).
