# The infographic standard — what every PyForge poster must carry

Companion to `SPEC.md` (HERALD-CAP-14). This file is the standard's single home;
`docs/how-to/presentation-deck.md` points here. **Unifying Strategy**
(`presentations/pyforge-unifying-strategy/project/PyForge Unifying Strategy Infographic
standalone.html`) is the structure, acts and length reference. **Warden**
(`presentations/pyforge-warden/project/Warden Infographic standalone.html`) is the density and
visual-form reference. Both are byte-exact on disk; measured 2026-09-13.

> **Standing:** amended 2026-11-28 (spec-pyforge-herald HERALD-CAP-8, HERALD-CAP-14, HERALD-CAP-20, HERALD-CAP-55 and HERALD-CAP-65 as amended or
> minted that day; Epic 67). A poster states the present: content floors replace the byte floor, Act VI is now /
> next / later and the creed, the README ledger is one current row with no Design etag column, and fonts are bundled.
> The measured references below are a record of 2026-09-13; their byte column is no longer a floor.

## Measured references

| Poster | Bytes | Sections | Act bands | Inline SVGs | Role |
|---|---|---|---|---|---|
| Unifying Strategy (2026-08-26 pilot) | 128,783 | 21 | 6 | 9 | structure · acts · length |
| Warden, as rebuilt 2026-09-13 (Story 20.10) | 295,079 | 33 | 6 | 26 (4 diagrams + 22 glyphs) | density · visual form |
| Warden, July original — plain content | 192,472 | 18 | 0 | 15 | the form this rebuild preserved |
| Marshal (2026-07-31 rebuild) | 91,340 | 19 | 6 | 3 | the first six-act family member |

**Correction (2026-09-13, found by Story 20.10):** the 411,764 B figure the July inventory carried
for the Warden reference was a Claude Design *bundle* — 192,472 B of HTML JSON-encoded inside a
`__bundler/template` script, plus ~205 KB of base64 fonts and Design runtime, an `<x-dc>` wrapper,
and icon glyphs with mangled `viewBox`es. None of that is poster content and the standard forbids
it. The honest reference is the plain content, and every measurement in this file is of plain
content. The eight station posters rebuilt on 2026-09-13 (Stories 20.3–20.10) measure 112,843 –
295,079 B, 21 – 33 sections, 4 – 26 SVGs, 6 – 11 tables — each recorded in its deck README ledger.

## Floors — a poster below any one of these is not current

| Floor | Value | Measured how |
|---|---|---|
| Act bands | exactly six, `ACT I` … `ACT VI`, full-bleed dark bands in arc order | count of distinct `ACT <roman>` labels |
| Numbered sections | ≥ 18, numbered `01`… continuously, each under one act | `<section` count minus act bands |
| Inline diagrams | ≥ 3 `<svg>` blocks in Modernist tokens, no raster images | `<svg` count |
| Tables | ≥ 3 (`<table>` or a grid-rendered table equivalent) | `<table` count, grids by eye |
| Cast cards | every station a full card — role paragraph, CLI verbs, status chip — never a motto-only stub | review |
| Facts | every count, version, status, date resolves to a `facts.yaml` row (`facts-ledger.md`) | the `deck-facts --check` advisory |
| Render | headless full-page PNG at 1240 px wide, no clipped or blank region | reviewer looks at the PNG |
| Present tense | no Story, Epic or pull-request id and no dated narrative in running text; a count or date shown is a marked fact under the one generated "as of" stamp (HERALD-CAP-65) | `tests/unit/test_deck_history.py` and the `deck-currency` check |
| Offline | renders from disk with the bundled fonts (Archivo, Source Serif 4, Inter and one monospace face); no remote reference, fonts included (HERALD-CAP-55) | open the file with the network off |

## Three hazards `--refresh` cannot save you from

1. **Hand-counted prose.** `--refresh` rewrites marked literals only. A sentence like "three
   stations are complete on both rows" is a count no row backs, so it silently goes wrong when a
   ledger moves. Write such a claim as a marked fact or not at all.
2. **SVG `<text>` is swept.** Diagram labels are visible text to the checker, so no `n/n`, `x.y.z`
   or `YYYY-MM-DD` literal may sit in one unless it is marked (`<tspan data-fact="…">`).
3. **`.tag{display:inline-flex}` fuses tokens.** It swallows the whitespace around a marked span,
   so `bmad-loop 0.11.1` renders as `bmad-loop0.11.1`. Use `inline-block`.

## The six-act arc

| Act | Band label (adapt per subject) | Story-arc phase | Sections it carries |
|---|---|---|---|
| I | the problem and the model | friction → insight | 01 the problem · 02 the pipeline / tiers / topology · the contract at a glance |
| II | the cast | the actors | the station and its neighbours as full cards · the sub-agent team · the persona/skills map |
| III | running the line | mechanics, in time | one unit's journey · the ways work flows · the autonomy gradient · phase × persona × skills · the relay |
| IV | the product | what it is today | the CLI and surface · the doctrine band · the stack table · which tool when · escalation and ledger |
| V | who it serves, where it runs | value, by leader | per-leader value · enterprise and air-gap · integration seams |
| VI | the road ahead | what comes next | now / next / later · the creed (closing band) |

Reorder sections to serve the arc; renumber mechanically. The masthead precedes Act I: kicker
line (chain · owner · spec id), display-brand `<h1>`, one-line spec slug, a one-paragraph
thesis, tag chips, and a five-cell stat strip — every stat a ledger row.

## The section set (Warden pattern, adapt names per subject)

problem · pipeline or tiers · cast · journey · flows · autonomy gradient · phase × persona ×
skills · relay · shipped product · doctrine band · stack table · which-tool-when · escalation
and ledger · per-leader value · enterprise and air-gap · integration seams · now / next /
later · creed. A seed, programs-shipped or receipts section tells history and has no place (HERALD-CAP-8, HERALD-CAP-65). Drop a section only when the subject genuinely has no content for
it, and say so in the README ledger.

## Diagram set (three minimum)

A topology (hub-and-spoke or tiers), a flow (relay baton or pipeline), and a ladder or
gradient (gates, autonomy, or the roadmap). `viewBox` 1128 wide; `<text>` in Archivo; ink
`#201e1d`, accent `#ec3013`, light `#f3f2f2`, accent-tint `#fbe4de`; arrows via a `<marker>`.

## Authoring template

Copy the `<head>` token block (with the bundled fonts in place of any remote font link), masthead,
act band and numbered-section markup from the Unifying Strategy poster; keep the section header shape (accent number + `<h2>` on a 2 px ink
rule) and the act band shape (`ACT n` in accent-400 tracking, band title, phase caption on a
dark full-bleed `margin:40px -56px 0` band). Page frame `width:1240px; padding:56px 56px 0`.
Close with the creed band on the accent colour. No `<x-dc>` wrapper and no `support.js`: the
Design-wrapped head that carried them retired on 2026-11-28 (HERALD-CAP-20).

## The README ledger row a poster carries

One current row, rewritten at each refresh; its earlier values are git's history, never more rows.

```
| Artifact | Measured | Notes |
| `<Name> Infographic standalone.html` | <n> sections · 6 acts · <n> SVG · <n> tables · facts <n>/<n> | as of <the generated stamp>; page <h> px; Infographic Deck derived from it |
```
