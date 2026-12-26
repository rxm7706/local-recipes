# PyForge-Scribe deck (`pyforge.scribe`)

The deck family for **PyForge Scribe** — the Chronicler, the PyForge Guild's inward voice: where Herald tells the world,
Scribe tells the team. Motto: *"Capture the decision. Keep the graph. Answer from memory."* Station Dream:
`docs/dreams/pyforge-scribe.md`; Spec: `spec-pyforge-scribe`, with its public contract in `contract.md`; the station's
grammar is `scribe` (also `pyforge scribe`).

Every surface states the present: each count, version, status and date it prints is a `data-fact` mark resolving to a
row of `facts.yaml`, re-derived from tracked sources at each refresh. The deck is built and kept in this repository;
published Claude Artifacts are where people view, comment and edit, and those edits come back by hand at the next
refresh (`herald deck hand-merge`, then `herald deck record-publish`). Publishing is the operator's act.

## Artifacts

| Surface | Path | Made how |
|---|---|---|
| Poster (the six-act infographic) | `project/PyForge Scribe Infographic standalone.html` | hand-authored to `infographic-standard.md`; bundled fonts inlined, renders offline |
| Infographic Deck (1920×1080 slides of the poster) | `project/PyForge Scribe - Infographic Deck.dc.html` | derived: `deck-trio pyforge-scribe --deck` |
| Deck prototype (the React deck's source) | `project/PyForge Scribe.dc.html` | hand-authored; `npm run extract` writes `src/slides/` |
| Executive Summary (one 1920×1080 page) | `project/PyForge Scribe - Executive Summary.dc.html` | hand-authored; bundled fonts inlined |
| Marp sources | `src/marp/pyforge-scribe-{deck,executive-summary,infographic}-2026-09-15.md` | hand-authored |
| Narration | `src/marp/pyforge-scribe-narration-2026-07-31.md`, `src/marp/pyforge-scribe-infographic-deck-narration-2026-07-31.md` | the prototype's speaker notes; one scene per poster section |
| Marp standalone HTML and pptx | `src/marp/pyforge-scribe-infographic-standalone-2026-09-15.html`, `src/pptx/*.pptx` | derived: `deck-export pyforge-scribe`, one current file per kind, each with a `.stamp.json` of its input hashes |
| React/JSX deck | `src/`, built to `dist/` (gitignored) | Vite; engine files under `src/deck/` stay byte-identical across the family |

## Refresh

From the repository root, reading each exit code:

```
pixi run -e pyforge-guild deck-facts pyforge-scribe --refresh      # re-derive facts.yaml, rewrite marked literals
(cd presentations/pyforge-scribe && npm ci && npm run extract && npm run build)
pixi run -e pyforge-guild deck-trio pyforge-scribe --deck          # the Infographic Deck from the poster
pixi run -e pyforge-guild deck-export pyforge-scribe               # Marp HTML + pptx, only where an input hash moved
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-scribe
pixi run -e pyforge-guild deck-facts pyforge-scribe --check
pixi run -e pyforge-herald deck-qa pyforge-scribe                  # visual QA over dist/
```

`pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-scribe` runs the facts, trio and export steps in one pass.

## Keymap (React deck)

`→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview · `S` presenter (notes + timer) ·
`F` fullscreen · `?` help · `Esc` back. The slide index mirrors to the URL hash (`#/12`).

## Current measurement

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Scribe Infographic standalone.html` | 21 numbered sections · 6 acts · 4 SVG · 7 tables · facts 165/165 | as of the tree `facts.yaml` records; page 20373 px at 1240 px wide; Infographic Deck derived from it (32 slides) |
