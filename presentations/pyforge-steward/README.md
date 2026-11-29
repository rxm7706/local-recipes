# PyForge Steward deck (`pyforge.steward`)

The station deck for **Steward**, the Provisioner — the PyForge Guild's platform, deployment and
operations station: the environments and machines the factory stands on, the Pages site and the
platform it deploys, the credential lifecycle, declared budget ceilings, the BMAD core and suite,
and Foundry Platform (`src/platform/`, `spec-pyforge-unifying-strategy`), the host it owns. Motto: *"Provision the line. Hold the
keys. Keep the lights on."* Its story is the station's present state, drawn from
`docs/dreams/pyforge-steward.md`, `spec-pyforge-steward` (`SPEC.md`, `contract.md`), the
`pyforge-steward` skill and the station's own `--help`. History lives in git and the memlogs, never
on a slide.

The method, the artifact dependency tree and the Standard export set are in
`docs/how-to/presentation-deck.md`; the poster's floors are in
`_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/infographic-standard.md`.

## Artifacts

| File | Kind | Made by |
|---|---|---|
| `project/PyForge Steward Infographic standalone.html` | the poster: six acts, Modernist palette, bundled fonts, renders offline | authored |
| `project/PyForge Steward.dc.html` | the slide prototype (1920×1080 sections) | authored |
| `project/PyForge Steward - Executive Summary.dc.html` | the one-slide executive summary | authored; `deck-export --format summary` writes its facts band |
| `project/PyForge Steward - Infographic Deck.dc.html` | the poster's acts and sections re-laid as slides | `deck-trio pyforge-steward --deck` |
| `src/slides/manifest.json`, `src/slides/fragments/*.html` | the React deck's slides | `npm run extract` |
| `src/marp/pyforge-steward-{deck,executive-summary,infographic}-<date>.md` | the Marp sources | authored |
| `src/marp/pyforge-steward-narration-<date>.md`, `src/marp/pyforge-steward-infographic-deck-narration-<date>.md` | narration extracts | rewritten with their deck |
| `src/marp/pyforge-steward-infographic-standalone-<date>.html`, `src/pptx/*.pptx` | the Standard export set, each with a `.stamp.json` of its input hashes | `deck-export pyforge-steward` |
| `facts.yaml` | the facts ledger every marked literal resolves to | `deck-facts pyforge-steward` |

This deck has no `published.json`: no published artifact is recorded for it. Publishing to
claude.ai is the operator's act; edits made there come back by hand at the next refresh
(`herald deck hand-merge`, then `herald deck record-publish`).

## Refresh the deck

From the repository root, reading every exit code:

```
pixi run -e pyforge-guild deck-facts pyforge-steward --refresh   # re-derive facts.yaml, rewrite marked literals
(cd presentations/pyforge-steward && npm run extract)              # React slides from the prototype
pixi run -e pyforge-guild deck-trio pyforge-steward --deck        # Infographic Deck from the poster
pixi run -e pyforge-guild deck-export pyforge-steward             # Marp HTML + PPTX, only where an input hash moved
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-steward
pixi run -e pyforge-guild deck-facts pyforge-steward --check
pixi run -e pyforge-herald deck-qa pyforge-steward                # after npm run build
```

`pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-steward` runs the facts and derive steps
in one command. The React deck needs Node: `npm ci` once in this folder, then `npm run dev` to
review and `npm run build` for the offline `dist/`.

Keymap: `→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview ·
`S` presenter (notes + timer) · `F` fullscreen · `?` help · `Esc` back. The slide index mirrors to
the URL hash (`#/12`). Engine files are byte-identical across every deck; apply an engine fix to all
decks in the same change.

## Ledger

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Steward Infographic standalone.html` | 21 sections · 6 acts · 4 SVG · 8 tables · 61 marks over 40 facts rows · 275,383 B | as of the tree `facts.yaml` records; page 24,463 px at 1240 px, no remote request; Infographic Deck derived from it (41 slides) |
