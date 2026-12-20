---
type: epic
title: "A deck is readable in the browser from its HTML twin (spec-pyforge-herald CAP-55)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-55, HERALD-REQ-40, HERALD-REQ-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# A deck is readable in the browser from its HTML twin (spec-pyforge-herald HERALD-CAP-55)

## Description

Minted 2026-09-28 (night) from the same Dream entry. The operator ruled that the viewer shows
Herald's own decks through their HTML twins, the Marp HTML and the React bundle, and that no
`.pptx` parser runs in the browser (PPTXjs was rejected). Decision D5 is on the Spec memlog; the
twins are served under AD-22, and AD-12's Pitch tab is amended. Both stories follow Epic 29
through station-local `Deps:`, so they also wait on steward Story 74.1.

**Measured 2026-09-28** (`cfae04e14b`):
- 15 current standalone twins (`src/marp/<slug>-infographic-standalone-<date>.html`). 2 of them
  load from another origin: agentic-sdlc's (fonts.googleapis.com) and pyforge-warden's (twemoji
  SVGs from cdn.jsdelivr.net).
- 14 React/JSX decks. Every `index.html` loads Google Fonts from fonts.googleapis.com and
  fonts.gstatic.com, and their `dist/` bundles are gitignored.

**HARD boundaries:**
- No browser-side `.pptx` parser, and no PPTXjs, jQuery or JSZip anywhere.
- No twin is published or served while it references another origin.
- A twin is served under the portal's own origin, with no CORS header.
- `dist/` stays gitignored (AD-4). A bundle lives in the store, never in git.
- Vendored fonts come from npm font packages resolved at build time; no font binary is tracked.
- Warden scans the vendored JavaScript like any other dependency; this epic adds no second verdict.
- Every story spec carries the `pyforge.herald.deck_viewer` flag block, and every PR carries the
  `maintenance` label.

## Outcome

Minted 2026-09-28 (night) from the same Dream entry.

## Requirements

- HERALD-CAP-55: a deck is readable in the browser from its HTML twin
- HERALD-REQ-40 (FR-10.3): Herald shall vendor fonts, scripts and images into each deck HTML twin, and refuse to publish a twin that names another origin ← HERALD-CAP-55
- HERALD-REQ-41 (FR-10.4): The django-herald portal shall list decks and show each twin in a sandboxed frame under the portal's origin, to callers with the herald role ← HERALD-CAP-55

## Done when

- Every story of this epic is done and requirements HERALD-CAP-55 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 30` (ledger key `epic-30`: done).
