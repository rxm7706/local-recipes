# PyForge-Mason deck (`pyforge.mason`)

The deck family for **PyForge-Mason** — the Artisan Builder, the PyForge Guild's dual-ecosystem package and
release craftsman. Motto: *"We forge the blocks. We bind the environment. We ship the structure."* Station Dream:
`docs/dreams/pyforge-mason.md`; Spec: `spec-pyforge-mason`; the station's grammar is `pyforge mason`, and recipe
knowledge stays in the skill at `.agents/skills/conda-forge-expert/` (the deck cites it, never restates it).

Every surface states the present: each count, version, status and date it prints is a `data-fact` mark resolving to a
row of `facts.yaml`, re-derived from tracked sources at each refresh. The deck is built and kept in this repository;
published Claude Artifacts are where people view, comment and edit, and those edits come back by hand at the next
refresh (`herald deck hand-merge`, then `herald deck record-publish`). Publishing is the operator's act.

## Artifacts

| Surface | Path | Made how |
|---|---|---|
| Poster (the six-act infographic) | `project/PyForge Mason Infographic standalone.html` | hand-authored to `infographic-standard.md`; bundled fonts inlined, renders offline |
| Infographic Deck (1920×1080 slides of the poster) | `project/PyForge Mason - Infographic Deck.dc.html` | derived: `deck-trio pyforge-mason --deck` |
| Deck prototype (the React deck's source) | `project/PyForge Mason.dc.html` | hand-authored; `npm run extract` writes `src/slides/` |
| Executive Summary (one 1920×1080 page) | `project/PyForge Mason - Executive Summary.dc.html` | hand-authored; bundled fonts inlined |
| Marp sources | `src/marp/pyforge-mason-{deck,executive-summary,infographic}-2026-09-15.md` | hand-authored |
| Narration | `src/marp/pyforge-mason-narration-2026-07-31.md`, `src/marp/pyforge-mason-infographic-deck-narration-2026-07-31.md` | the prototype's speaker notes; one scene per poster section |
| Marp standalone HTML and pptx | `src/marp/pyforge-mason-infographic-standalone-2026-09-15.html`, `src/pptx/*.pptx` | derived: `deck-export pyforge-mason`, one current file per kind, each with a `.stamp.json` of its input hashes |
| React/JSX deck | `src/`, built to `dist/` (gitignored) | Vite; engine files under `src/deck/` stay byte-identical across the family |

## Refresh

From the repository root, reading each exit code:

```
pixi run -e pyforge-guild deck-facts pyforge-mason --refresh      # re-derive facts.yaml, rewrite marked literals
(cd presentations/pyforge-mason && npm ci && npm run extract && npm run build)
pixi run -e pyforge-guild deck-trio pyforge-mason --deck          # the Infographic Deck from the poster
pixi run -e pyforge-guild deck-export pyforge-mason               # Marp HTML + pptx, only where an input hash moved
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-mason
pixi run -e pyforge-guild deck-facts pyforge-mason --check
pixi run -e pyforge-herald deck-qa pyforge-mason                  # visual QA over dist/
```

`pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-mason` runs the facts, trio and export steps in one pass.

## Keymap (React deck)

`→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview · `S` presenter (notes + timer) ·
`F` fullscreen · `?` help · `Esc` back. The slide index mirrors to the URL hash (`#/12`).

## Current measurement

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Mason Infographic standalone.html` | 22 numbered sections · 6 acts · 4 SVG · 9 tables · facts 164/164 | as of the tree `facts.yaml` records; page 21128 px at 1240 px wide; Infographic Deck derived from it (33 slides, none overflowing) |
