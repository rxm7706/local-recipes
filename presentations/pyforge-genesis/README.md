# PyForge Genesis deck (`pyforge.genesis`)

The Charter's deck: the master vision of the PyForge **"Dream to Code"** factory, told for the
whole fleet rather than one station. Its subject is the founding Dream,
`docs/dreams/pyforge-charter.md`, and its contract, the Charter's `GLDCHR-CAP` lines in the guild's initiative ticket
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`):
the Lexicon, the doctrine, the Guild and its Smiths (`docs/governance/guild-roster.json`), how a
Dream becomes code, where the model runs, and what comes next. Each station deck
(`presentations/pyforge-<station>/`) is one chapter of it. Display brand **PyForge · Dream to Code**
on the slides; slug `pyforge-genesis` in paths.

The deck states the present: every count, version and date it shows is a marked fact backed by
`facts.yaml`, under one generated "as of" stamp. It is authored and refreshed in this repository;
published Claude Artifacts are where people view, comment and edit it, and a wanted edit comes back
by hand at the next refresh run.

## Artifacts

| Source (authored) | What it is |
|---|---|
| `project/PyForge Genesis.dc.html` | the slide prototype: six acts, one `<section>` per 1920×1080 slide |
| `project/PyForge Genesis Infographic standalone.html` | the poster, to `infographic-standard.md`; offline, with the bundled Modernist fonts inlined |
| `project/PyForge Genesis - Executive Summary.dc.html` | the one-slide executive summary |
| `src/marp/pyforge-genesis-{deck,executive-summary,infographic}-<date>.md` | the three Marp sources |
| `src/marp/pyforge-genesis-narration-<date>.md`, `…-infographic-deck-narration-<date>.md` | the narration extracts, rewritten with their deck |

| Derived (never hand-edited) | Made by |
|---|---|
| `facts.yaml` and every marked literal | `deck-facts pyforge-genesis --refresh` |
| `src/slides/fragments/`, `src/slides/manifest.json` | `npm run extract` |
| `project/PyForge Genesis - Infographic Deck.dc.html` | `deck-trio pyforge-genesis --deck` |
| `src/marp/…-infographic-standalone-<date>.html`, `src/pptx/…-deck-<date>.pptx`, `src/pptx/…_infographic_deck-<date>.pptx` | `deck-export pyforge-genesis` |

Each derived export carries a `<file>.stamp.json` naming the hash of every input it was made from;
an export whose inputs did not move is not re-made.

## Refresh it

From the repository root (the full procedure: `docs/how-to/presentation-deck.md` § *The refresh run*):

```bash
pixi run -e pyforge-guild deck-facts pyforge-genesis --refresh            # facts.yaml + marked literals
(cd presentations/pyforge-genesis && npm ci && npm run extract && npm run build)
pixi run -e pyforge-guild deck-trio pyforge-genesis --deck                # the Infographic Deck
pixi run -e pyforge-guild deck-export pyforge-genesis --format all        # ledger band + Marp exports
pixi run -e pyforge-guild deck-currency -- --deck pyforge-genesis         # the currency check
pixi run -e pyforge-herald deck-qa pyforge-genesis                        # visual QA of the built deck
```

`npm ci` installs the deck's engine (Vite, React, the bundled Archivo faces); npm blocks esbuild's
install script until `npm approve-scripts esbuild && npm rebuild esbuild`. Keymap: `→`/`Space` next ·
`←` prev · `O` overview · `S` presenter · `F` fullscreen · `?` help · `#/n` deep links.

## The poster, measured

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Genesis Infographic standalone.html` | 27 sections · 6 acts · 4 SVG · 14 tables · facts 167/167 | as of the poster's generated stamp; page 24167 px at 1240 px wide; Infographic Deck derived from it |

Every floor of the standard holds: the cast cards are full for every roster station, the poster loads
no remote reference, and the section set is the standard's with three subject adaptations — one
Dream's journey from paragraph to merged code (§11), the two persona layers as the sub-agent team
(§09), and the station surfaces and their refusals as the shipped product (§17). Two sections are
Charter-only: the Lexicon (§03) and the branding law (§08). The Dream tier by status (§12) prints a
count only where `facts.yaml` has a row, and names a status without one.
