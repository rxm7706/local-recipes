# PyForge Atlas deck (`pyforge.atlas`)

The deck family for **Atlas**, the Guild's Navigator: the conda-forge intelligence layer, declarative
**Kedro + Dagster + DuckDB** dataflow an agent workforce maintains, with a Boring Semantic Layer, Vizro boards,
an MCP face and an A2A channel. It states the present: what the tree holds at its last refresh, checked against
atlas's initiative ticket (its capability markers) and its `contract.md`, the skill at `.agents/skills/pyforge-atlas/`
and the station's own `pyforge atlas --help`. History lives in git and the memlogs, never on a slide.

Design brand **Atlas** on the slides; distribution slug `pyforge-atlas` in paths. Modernist palette — light
`#f3f2f2`, ink `#201e1d`, accent `#ec3013` — with the bundled Archivo and IBM Plex Mono faces
(`presentations/_design-systems/modernist/fonts/`) inlined, so the poster renders offline.

## Artifacts

| File | Kind | Made by |
|---|---|---|
| `project/PyForge Atlas Infographic standalone.html` | the poster, six acts | authored |
| `project/PyForge Atlas.dc.html` | the slide prototype for the React deck | authored |
| `project/PyForge Atlas - Executive Summary.dc.html` | the one-slide executive summary | authored; its ledger band by `deck-export` |
| `src/marp/pyforge-atlas-{deck,executive-summary,infographic}-<date>.md` | the Marp sources | authored; ledger bands by `deck-export` |
| `src/marp/pyforge-atlas-narration-<date>.md` | narration, one scene per slide | extracted from the prototype's speaker notes |
| `src/marp/pyforge-atlas-infographic-deck-narration-<date>.md` | narration, one scene per act | rewritten with the poster |
| `facts.yaml` | the fact ledger every marked literal resolves to | `deck-facts` |
| `project/PyForge Atlas - Infographic Deck.dc.html` | the poster re-laid as 1920×1080 slides | `deck-trio` |
| `src/slides/fragments/`, `src/slides/manifest.json` | the React deck's slides | `npm run extract` |
| `src/marp/…-infographic-standalone-<date>.html`, `src/pptx/*.pptx` | the Standard export set | `deck-export` |

Every derived file carries a `<file>.stamp.json` naming its input hashes; it re-derives only when an input moves.
Never hand-edit a derived file. The prototype and the Executive Summary are static HTML with no runtime, so they
render offline; `src/deck/*` is the engine every deck shares byte for byte.

## Refresh it

From the repository root:

```bash
pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-atlas   # facts, Infographic Deck, exports — hash-gated
cd presentations/pyforge-atlas && npm ci && npm run extract && npm run build && cd -
pixi run -e pyforge-guild deck-currency -- --deck pyforge-atlas    # structural drift: no finding when current
pixi run -e pyforge-guild deck-facts pyforge-atlas --check         # unmarked, mismatch, drifted facts
pixi run -e pyforge-herald deck-qa pyforge-atlas                   # renders the built deck; contact sheet under .herald/deck-qa/
```

Edits made to a published artifact come back by hand: `herald deck hand-merge pyforge-atlas --fetched <dir>`
lists them against the recorded version, and after the operator publishes, `herald deck record-publish` records it.
Publishing to claude.ai is the operator's act. The full procedure is `docs/how-to/presentation-deck.md`.

## The React deck

`npm run dev` serves it at `localhost:5173`; `npm run build` writes the offline bundle to `dist/` (gitignored).
npm blocks esbuild's install script until `npm approve-scripts esbuild && npm rebuild esbuild`; the
`allowScripts` entry in `package.json` is committed.

| Key | Action |
|---|---|
| `→` · `Space` · `PgDn` | Next slide |
| `←` · `PgUp` | Previous |
| `Home` · `End` | First / last |
| `O` | Overview grid |
| `S` | Presenter view (notes + timer) |
| `F` | Fullscreen |
| `?` | Keyboard cheat-sheet |
| `Esc` | Back to the deck |

The current slide mirrors to the URL hash (`#/12`), so every slide is deep-linkable.

Six acts, poster and deck alike: **I** the map nobody could redraw (the problem, the dataflow, the pipelines and
the contract) · **II** the cast · **III** running the line · **IV** the product · **V** who it serves, where it runs ·
**VI** the road ahead (now · next · later, then the creed).

## Ledger

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Atlas Infographic standalone.html` | 21 numbered sections + creed · 6 acts · 3 SVG · 8 tables · facts 148/148 | as of the poster's generated stamp; page 20,573 px at 1240 px, no overflow, no remote request; Infographic Deck derived from it |
