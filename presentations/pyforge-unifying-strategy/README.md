# Foundry Platform deck (`pyforge-unifying-strategy`)

The deck for **Foundry Platform**, steward's chain `spec-pyforge-unifying-strategy`: how PyForge's stations
mount on one governed web host at `src/platform/` — with one interface, one sign-in,
one command grammar, one event backbone and one query plane, and the governance an offline, regulated
estate needs (auditable, controlled, contained, honest, recoverable). The product name on the slides is
**Foundry Platform**; the slug in paths is `pyforge-unifying-strategy`.

Its story is the chain's present state, drawn from `docs/dreams/pyforge-unifying-strategy.md`, the Spec (its
`UNIFY-CAP` lines and their verified lines in steward's initiative ticket,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md`) and its companions
under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-unifying-strategy/` (`stack.md`,
`resilience-invariants.md`, `convergence.md`), each station's `contract.md` and skill, the host code
under `src/platform/` and `src/shared/packages/django-pyforge/`, and herald's dossier § A→B for the
cutover framing. History lives in git and the memlogs, never on a slide.

The method, the artifact dependency tree and the Standard export set are in
`docs/how-to/presentation-deck.md`; the poster's floors are in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md`.

## Artifacts

| File | Kind | Made by |
|---|---|---|
| `project/PyForge Unifying Strategy Infographic standalone.html` | the poster: six acts, Modernist palette, bundled fonts, renders offline | authored |
| `project/Unifying Strategy Deck.dc.html` | the slide prototype (1920×1080 sections, six acts) | authored |
| `project/PyForge Unifying Strategy - Executive Summary.dc.html` | the one-slide executive summary | authored; `deck-export --format summary` writes its facts band |
| `project/PyForge Story.dc.html` | the platform narrative, a long-form page | authored |
| `project/PyForge Unifying Strategy - Infographic Deck.dc.html` | the poster's acts and sections re-laid as slides | `deck-trio pyforge-unifying-strategy --deck` |
| `src/marp/pyforge-unifying-strategy-{deck,executive-summary,infographic}-<date>.md` | the Marp sources | authored |
| `src/marp/pyforge-unifying-strategy-infographic-standalone-<date>.html`, `src/pptx/*.pptx` | the Standard export set, each with a `.stamp.json` of its input hashes | `deck-export pyforge-unifying-strategy` |
| `facts.yaml` | the facts ledger every marked literal resolves to | `deck-facts pyforge-unifying-strategy` |

This deck has no React engine (`src/deck/`, `src/slides/`, `dist/`), so it has no `npm run extract` step
and herald's visual QA (`deck-qa`, which reads a built `dist/`) has nothing to judge; review the poster and
the slides from headless renders instead. It has no `published.json`: no published artifact is recorded for
it. Publishing to claude.ai is the operator's act; edits made there come back by hand at the next refresh
(`herald deck hand-merge`, then `herald deck record-publish`).

## Refresh the deck

From the repository root, reading every exit code:

```
pixi run -e pyforge-guild deck-facts pyforge-unifying-strategy --refresh   # re-derive facts.yaml, rewrite marked literals
pixi run -e pyforge-guild deck-trio pyforge-unifying-strategy --deck       # Infographic Deck from the poster
pixi run -e pyforge-guild deck-export pyforge-unifying-strategy            # Marp HTML + PPTX, only where an input hash moved
pixi run -e pyforge-guild deck-currency -- --json --deck pyforge-unifying-strategy
pixi run -e pyforge-guild deck-facts pyforge-unifying-strategy --check
```

`pixi run -e pyforge-herald deck-sync-all -- --slug pyforge-unifying-strategy` runs the facts and derive
steps in one command.

## Ledger

| Artifact | Measured | Notes |
|---|---|---|
| `PyForge Unifying Strategy Infographic standalone.html` | 23 sections · 6 acts · 6 SVG · 5 tables · 27 marks over 34 facts rows · 221,624 B | as of the tree `facts.yaml` records; page 17,955 px at 1240 px, no remote request; Infographic Deck derived from it (33 slides) |
