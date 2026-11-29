# PyForge Herald deck (`pyforge.herald`)

The station deck for **Herald**, the Proclaimer — the voice and visual surface of the PyForge Dream-to-Code factory.
Motto: *"Capture the dream. Illustrate the telemetry. Proclaim the release."* Dream: `docs/dreams/pyforge-herald.md`;
Spec: `spec-pyforge-herald`. The deck states the tree as it is on the day of its last refresh; its history lives in git
and in the memlogs.

How to author, refresh and check a deck: `docs/how-to/presentation-deck.md`. The poster's standard:
`_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/infographic-standard.md`.

## Artifacts

Every source is tracked here and authored in the repository; every derived file is re-derived from it, never edited.

| File | What it is | Made by |
|---|---|---|
| `project/PyForge Herald.dc.html` | the slide prototype: one 1920×1080 `<section>` per slide, six acts | authored |
| `src/slides/fragments/`, `src/slides/manifest.json` | the React deck's slides and speaker notes | `npm run extract` |
| `dist/` | the static bundle (gitignored) | `npm run build` |
| `project/PyForge Herald Infographic standalone.html` | the poster, with the bundled fonts inlined | authored |
| `project/PyForge Herald - Infographic Deck.dc.html` | the poster's numbered sections as slides, with its stamp | `deck-trio pyforge-herald --deck` |
| `project/PyForge Herald - Executive Summary.dc.html` | the one-page summary | authored; `deck-export pyforge-herald --format summary` writes its facts band |
| `src/marp/pyforge-herald-deck-<date>.md`, `-executive-summary-<date>.md`, `-infographic-<date>.md` | the Marp sources | authored |
| `src/marp/pyforge-herald-narration-<date>.md`, `-infographic-deck-narration-<date>.md` | the narration extracts | rewritten with the deck and the poster |
| `src/marp/pyforge-herald-infographic-standalone-<date>.html` | the Marp HTML render, with its stamp | `deck-export pyforge-herald` |
| `src/pptx/pyforge-herald-deck-<date>.pptx`, `src/pptx/pyforge-herald_infographic_deck-<date>.pptx` | the PowerPoint exports, each with its stamp | `deck-export pyforge-herald` |
| `facts.yaml` | the fact ledger behind every marked count, version, status and date | `deck-facts pyforge-herald --refresh` |

Each `<file>.stamp.json` names the sha256 of every input the file was made from and the versions of the tools that made
it, so a refresh of an unchanged deck writes nothing. When the operator publishes the deck or the poster as a Claude
Artifact, `herald deck record-publish` writes its url and version id to `published.json`, where the next hand merge
starts.

## Refresh it

From the repository root:

```bash
pixi run -e pyforge-herald herald deck hand-merge pyforge-herald --fetched <dir>   # only once a publish is recorded
pixi run -e pyforge-herald herald deck sync-all --slug pyforge-herald              # facts, Infographic Deck, exports
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-herald           # verdict current, no finding
pixi run -e pyforge-guild deck-facts pyforge-herald --check                       # no unmarked, mismatch or drifted fact
pixi run -e pyforge-herald deck-qa pyforge-herald                                 # after npm run extract && npm run build
```

## The React deck

```
npm ci                                                 # npm 11+ also needs: npm approve-scripts esbuild && npm rebuild esbuild
npm run extract && npm run dev
```

`→`/`Space`/`PgDn` next · `←`/`PgUp` prev · `Home`/`End` first/last · `O` overview · `S` presenter (notes + timer) ·
`F` fullscreen · `?` help · `Esc` back. The slide index mirrors to the URL hash (`#/12`). The engine files under
`src/deck/` and `src/slides/index.js` are byte-identical across every deck; an engine fix goes to all of them in one
change.

## Poster ledger

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Herald Infographic standalone.html` | 21 sections · 6 acts · 4 SVG · 9 tables · facts 42/42 | as of `tree_commit_date` 2026-11-28; page 15,980 px at 1240 px; offline (bundled Archivo and IBM Plex Mono); Infographic Deck derived from it |
