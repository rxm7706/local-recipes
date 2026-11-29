# PyForge Marshal deck (`pyforge.marshal`)

The deck family for **Marshal**, the Commander — the PyForge Guild's build-factory supervisor and BMAD-method
orchestrator, and the station that tells the whole Dream-to-Code operating model: the Guild, the BMAD team, the line
one story travels, the CLI and its contract, and the road ahead. Motto: *"Enforce the spec. Guard the boundaries. Run
the line."* Display brand **Marshal** on the slides; distribution slug `pyforge-marshal` in paths.

Every count, version and status the deck shows is a row of `facts.yaml`, re-derived from tracked sources; the
standard the poster meets is
`_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/infographic-standard.md`, and the
workflow is `docs/how-to/presentation-deck.md`.

## Artifacts

| Artifact | What it is | Made by |
|---|---|---|
| `project/PyForge Marshal Infographic standalone.html` | the poster — six acts, 21 numbered sections, bundled fonts | hand-authored |
| `project/PyForge Marshal.dc.html` | the React deck's prototype: one 1920×1080 `<section>` per slide, with speaker notes | hand-authored |
| `project/PyForge Marshal - Executive Summary.dc.html` | the 1080p one-shot summary | hand-authored |
| `project/PyForge Marshal - Infographic Deck.dc.html` | the poster laid out as slides | `deck-trio --deck` |
| `src/slides/fragments/`, `src/slides/manifest.json` | the React deck's slides | `npm run extract` |
| `src/marp/pyforge-marshal-{deck,executive-summary,infographic}-<date>.md` | the Marp sources | hand-authored |
| `src/marp/pyforge-marshal-narration-<date>.md` | the prototype's speaker notes, scene by scene | regenerated with the prototype |
| `src/marp/pyforge-marshal-infographic-deck-narration-<date>.md` | the Infographic Deck's narration | hand-authored |
| `src/marp/pyforge-ecosystem-master-script-<date>.md` | the long-form narration of the whole operating model | hand-authored |
| `src/marp/pyforge-marshal-infographic-standalone-<date>.html`, `src/pptx/*.pptx` | the Marp HTML and the two pptx | `deck-export` |
| `facts.yaml` | the fact ledger every marked literal resolves to | `deck-facts --refresh` |

Each derived file carries a `<file>.stamp.json` recording its inputs' hashes and tool versions, so a refresh re-derives
it only when an input moved.

## Refresh it

From the repository root:

```bash
pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-marshal      # facts, Infographic Deck and exports, on moved inputs
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-marshal # the currency check: verdict and findings
pixi run -e pyforge-guild deck-facts pyforge-marshal --check             # marked literals against the ledger
```

After editing the prototype, re-derive the React slides and look at them:

```bash
cd presentations/pyforge-marshal
npm ci                       # once, when node_modules is missing
npm run extract              # fragments + manifest from the prototype
npm run build                # the offline dist/
npm run dev                  # review in the browser
cd ../.. && pixi run -e pyforge-herald deck-qa pyforge-marshal
```

Published Claude Artifacts are where people view, comment and edit; their edits come back by hand at the next refresh
(`herald deck hand-merge`, then `herald deck record-publish`). Publishing is the operator's act.

## Keymap

`→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview · `S` presenter (notes + timer) ·
`F` fullscreen · `?` help · `Esc` back. The slide index mirrors to the URL hash (`#/12`). The engine files under
`src/deck/` stay byte-identical across every deck.

## Ledger

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Marshal Infographic standalone.html` | 21 sections · 6 acts · 4 SVG · 7 tables · facts 203/203 | as of 2026-11-28; page 16,946 px at 1240 px; Infographic Deck derived from it |
