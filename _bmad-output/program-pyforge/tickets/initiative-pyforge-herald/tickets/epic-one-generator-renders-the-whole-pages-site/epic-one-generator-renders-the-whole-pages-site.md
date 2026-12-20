---
type: epic
title: "One generator renders the whole Pages site (spec-pyforge-herald CAP-61)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-61, HERALD-REQ-35, HERALD-REQ-48]
sources: []
companions: []
after: []
status: done
risk: low
---

# One generator renders the whole Pages site (spec-pyforge-herald HERALD-CAP-61)

## Description

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M3),
via `bmad-spec` (HERALD-CAP-61, FR-12.4..FR-12.5; AD-23 added). The target is the holistic site the operator described on
2026-10-13 (Docs, Overview, Dossier, Infographics, Decks, Pipelines, Dashboards, fleet and guild status, Changes), built
by Astro alone from tracked files, Guild-step inputs and downloaded artifacts, with `docsite/` gone at the end. The
operator approved a design preview of the home and the fleet board on 2026-10-14. **HARD boundaries:**
- One generator (AD-23): every new page is an Astro page, component or content collection under `docs-site/src/`; no
  new template language, renderer or copy step. The five files vendored from BMAD-METHOD stay hash-pinned.
- Every URL the 2026-10-13 artifact served keeps working; the 44 legacy redirects stay (operator ruling 2026-10-13);
  `docs/` never moves; no third-party origin loads (AD-21).
- The Jinja path stays behind `pyforge.herald.pages_one_generator` until Story 43.7 retires both; each story's golden
  or parity test compares the two paths while both exist.
- `docs/map.yaml` `sections:` is doctor's (`pyforge-doctor:DOCTOR-CAP-90`, Story 48.1); Story 43.7 makes the generator read it.

## Outcome

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M3), via `bmad-spec` (HERALD-CAP-61, FR-12.4..FR-12.5; AD-23 added).

## Requirements

- HERALD-CAP-61: one generator renders the whole Pages site
- HERALD-REQ-35 (FR-12.4): One Astro generator shall render every prefix of the Pages artifact: the dossier, the overview, the gallery and the deck family pages ← HERALD-CAP-61
- HERALD-REQ-48 (FR-12.5): The docs-site build shall count every dossier figure, name its build on every page it owns and publish `/llms.txt` for agents ← HERALD-CAP-61, HERALD-CAP-46

## Done when

- Every story of this epic is done and requirements HERALD-CAP-61 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 43` (ledger key `epic-43`: done).
