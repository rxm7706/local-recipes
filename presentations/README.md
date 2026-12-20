# presentations/ — the deck family

One folder per deck. The repository is the only source of every deck: the published Claude Artifacts are
copies people view, comment on and edit, and their edits come back by hand at the next refresh.

**Before editing anything here, read
[`docs/how-to/presentation-deck.md`](../docs/how-to/presentation-deck.md).** It names the folders of the
family (§ *The deck family*), which file is a source and which is derived (§ *Artifact dependency tree &
editing surfaces*), the refresh run (§ *The refresh run*), the currency check (§ *The check*) and the
operator's publish (§ *The operator's publish*). Each deck's own `README.md` says what the deck is, lists
its artifacts and gives its current measurement.

**To refresh the whole family, or one deck, run `herald deck sync-all [--slug <slug>] [--dry-run]`**
(pixi: `deck-sync-all`). **To check it, run `pixi run -e pyforge-guild deck-currency`**; a
deck is `current` or `drifted`, and each finding names the file and the claim.

**Infographic posters** (`project/<Name> Infographic standalone.html`) follow
[`infographic-standard.md`](../_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md), a companion of herald's initiative ticket:
six acts, full depth, inline diagrams, every count a `facts.yaml` row.

Decks outside the kept family live under `archive/presentations/<slug>/`. The deck pipeline, the check,
the fleet scan and herald's tests read `presentations/` only.

## Design systems (`_design-systems/`)

Modernist, Broadsheet and Nocturne style the decks; they are not decks, so `herald deck sync-all`, the
check and `scripts/fleet_scan.py` skip `_design-systems/`. Each `_design-systems/<name>/` holds:

| Path | What it is |
|---|---|
| `<name>/` (tokens, `styles.css`, `components/`, `foundations/`, `templates/`) | the design system's text sources |
| `<name>/artifact/` | the sources of that design system's Claude Design System artifact |
| `modernist/fonts/` | the Modernist faces (Archivo, IBM Plex Mono) as `woff2` with their OFL licences; decks inline them, so no deck loads a remote font |
| `_generator/` | the scripts that regenerate each artifact's generated sources (its own `README.md` says how) |
