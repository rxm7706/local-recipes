# Warden deck (`pyforge.warden`)

The deck family for **Warden** — the PyForge Guild's Guardian, the compliance gate that never false-greens: one CLI over
both Python ecosystems (PyPI and conda-forge), four live axes of dependency trust (hygiene, security, license, currency)
with provenance and maintenance named and unbuilt, one schema-validated report behind one exit code. Station Dream:
`docs/dreams/pyforge-warden.md`; Spec: `spec-pyforge-warden` (its public contract is the Spec's `contract.md`); the
station's grammar is `warden scan` / `pyforge warden scan`.

This poster is the family's density and visual-form reference (`infographic-standard.md`).

Every surface states the present: each count, version, status and date it prints is a `data-fact` mark resolving to a
row of `facts.yaml`, re-derived from tracked sources at each refresh. The deck is built and kept in this repository;
published Claude Artifacts are where people view, comment and edit, and those edits come back by hand at the next
refresh (`herald deck hand-merge`, then `herald deck record-publish`). Publishing is the operator's act.

## Artifacts

| Surface | Path | Made how |
|---|---|---|
| Poster (the six-act infographic) | `project/Warden Infographic standalone.html` | hand-authored to `infographic-standard.md`; bundled fonts inlined, renders offline |
| Infographic Deck (1920×1080 slides of the poster) | `project/Warden - Infographic Deck.dc.html` | derived: `deck-trio pyforge-warden --deck` |
| Deck prototype (the React deck's source) | `project/Warden Deck.dc.html` | hand-authored; `npm run extract` writes `src/slides/` |
| Executive Summary (one 1920×1080 page) | `project/Warden - Executive Summary.dc.html` | hand-authored; bundled fonts inlined |
| Marp sources | `src/marp/pyforge-warden-{deck,executive-summary,infographic}-2026-09-15.md` | the deck and executive summary hand-authored; the infographic source and the Infographic Deck narration follow the poster's sections |
| Narration | `src/marp/warden-deck-narration-2026-07-31.md`, `src/marp/warden-infographic-deck-narration-2026-07-31.md` | the prototype's speaker notes; one scene per Infographic Deck slide |
| Marp standalone HTML and pptx | `src/marp/pyforge-warden-infographic-standalone-2026-09-15.html`, `src/pptx/*.pptx` | derived: `deck-export pyforge-warden`, one current file per kind, each with a `.stamp.json` of its input hashes |
| React/JSX deck | `src/`, built to `dist/` (gitignored) | Vite; engine files under `src/deck/` stay byte-identical across the family |

## Refresh

From the repository root, reading each exit code:

```
pixi run -e pyforge-guild deck-facts pyforge-warden --refresh      # re-derive facts.yaml, rewrite marked literals
(cd presentations/pyforge-warden && npm ci && npm run extract && npm run build)
pixi run -e pyforge-guild deck-trio pyforge-warden --deck          # the Infographic Deck from the poster
pixi run -e pyforge-guild deck-export pyforge-warden               # Marp HTML + pptx, only where an input hash moved
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-warden
pixi run -e pyforge-guild deck-facts pyforge-warden --check
pixi run -e pyforge-herald deck-qa pyforge-warden                  # visual QA over dist/
```

`pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-warden` runs the facts, trio and export steps in one pass.

## Keymap (React deck)

`→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview · `S` presenter (notes + timer) ·
`F` fullscreen · `?` help · `Esc` back. The slide index mirrors to the URL hash (`#/12`).

## Current measurement

| Artifact | Measured | Notes |
|---|---|---|
| `Warden Infographic standalone.html` | 30 numbered sections · 6 acts · 26 SVG · 16 tables · facts 158/158 | as of the tree `facts.yaml` records; page 34062 px at 1240 px wide; Infographic Deck derived from it (53 slides, none overflowing) |
