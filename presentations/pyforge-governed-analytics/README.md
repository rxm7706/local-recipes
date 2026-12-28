# Governed Analytics deck (`pyforge-governed-analytics`)

The deck family for **Governed Analytics**, a product planned as a Spec unit of steward: governed notebooks, pipelines and
dashboards on a regulated estate's own OpenShift, built from locked conda-forge packages with zero Helm, and a product the
next estate can take as it is. Its subject is the Dream, `docs/dreams/pyforge-governed-analytics.md`, and its contract, the
`GOVANL-CAP` lines of the Spec unit `pyforge-governed-analytics` in steward's initiative ticket
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/`): the estate it lands on,
the one core and its overlays, the wave road, the integration points, the cast that builds it and what it refuses.

The deck states the present: every count, version and date it shows is a marked fact backed by `facts.yaml`, under one
generated "as of" stamp. It is authored and refreshed in this repository and held in herald's deck roster like the station
decks. It is not published: publishing to claude.ai is the operator's act, and no `published.json` exists until the
operator publishes and records it.

## Artifacts

| Source (authored) | What it is |
|---|---|
| `project/Governed Analytics.dc.html` | the slide prototype: six acts, one `<section>` per 1920×1080 slide |
| `project/Governed Analytics Infographic standalone.html` | the poster, to `infographic-standard.md`; offline, with the bundled Modernist fonts inlined |
| `project/Governed Analytics - Executive Summary.dc.html` | the one-slide executive summary |
| `src/marp/pyforge-governed-analytics-{deck,executive-summary,infographic}-<date>.md` | the three Marp sources |

| Derived (never hand-edited) | Made by |
|---|---|
| `facts.yaml` and every marked literal | `deck-facts pyforge-governed-analytics --refresh` |
| `src/slides/fragments/`, `src/slides/manifest.json` | `npm run extract` |
| `project/Governed Analytics - Infographic Deck.dc.html` | `deck-trio pyforge-governed-analytics --deck` |
| `src/marp/…-infographic-standalone-<date>.html`, `src/pptx/…-deck-<date>.pptx`, `src/pptx/…_infographic_deck-<date>.pptx` | `deck-export pyforge-governed-analytics` |

Each derived export carries a `<file>.stamp.json` naming the hash of every input it was made from;
an export whose inputs did not move is not re-made.

## Refresh it

From the repository root (the full procedure: `docs/how-to/presentation-deck.md` § *The refresh run*):

```bash
pixi run -e pyforge-guild deck-facts pyforge-governed-analytics --refresh            # facts.yaml + marked literals
(cd presentations/pyforge-governed-analytics && npm ci && npm run extract && npm run build)
pixi run -e pyforge-guild deck-trio pyforge-governed-analytics --deck                # the Infographic Deck
pixi run -e pyforge-guild deck-export pyforge-governed-analytics --format all        # ledger band + Marp exports
pixi run -e pyforge-guild deck-currency -- --deck pyforge-governed-analytics         # the currency check
pixi run -e pyforge-herald deck-qa pyforge-governed-analytics                        # visual QA of the built deck
```

`npm ci` installs the deck's engine (Vite, React, the bundled Archivo faces); npm blocks esbuild's
install script until `npm approve-scripts esbuild && npm rebuild esbuild`. On a host whose kernel refuses Chrome's
user-namespace sandbox, the pptx exports need `CHROME_NO_SANDBOX=1` (marp's own switch; the browser stays the pinned
headless shell). Keymap: `→`/`Space` next · `←` prev · `O` overview · `S` presenter · `F` fullscreen · `?` help ·
`#/n` deep links.

## The poster, measured

| Artifact | Measured | Notes |
|---|---|---|
| `Governed Analytics Infographic standalone.html` | 23 sections · 6 acts · 4 SVG · 11 tables · facts 50/50 | as of the poster's generated stamp; page 15981 px at 1240 px wide; Infographic Deck derived from it |

Every floor of the standard holds: the cast cards are full for every roster station, the poster loads no remote
reference, and the section set is the standard's with the subject's own adaptations: the dual mandate (one core, any
estate), the Integration Points Registry and its Redis database map, the identity and pipeline flows, the desktop
profile, and the wave road from Wave 0 to the follow-on agent frames and provenance. The poster states a plan, not
shipped work: nothing it names is built until the operator approves the Stories.
