---
type: epic
title: "One registry orders the whole Pages site, and a stale site tells on itself (spec-pyforge-doctor CAP-90, CAP-91)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-90, DOCTOR-CAP-91, DOCTOR-REQ-23, DOCTOR-REQ-24]
sources: []
companions: []
after: []
status: done
risk: low
---

# One registry orders the whole Pages site, and a stale site tells on itself (spec-pyforge-doctor DOCTOR-CAP-90, DOCTOR-CAP-91)

## Description

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (one registry orders the whole site, and
a stale site tells on itself), via `bmad-spec` (DOCTOR-CAP-90 / FR-23, DOCTOR-CAP-91 / FR-24; AD-14 added), after herald's chain for
the Pages redesign (DOCTOR-CAP-60 / DOCTOR-CAP-61, Epics 42 and 43) was minted the same day from the herald Dream's lead entry *the
Pages deployment, redesigned* and the operator rulings of 2026-10-13 (`brainstorm-intent.md`). Measured then:
`docs/map.yaml` orders the four quadrants and herald's `site.yml` orders the herald menu, one generator reading both; the
Pages deploy sat in `waiting` from 2026-10-06 to 2026-10-12 and no detector saw it; `docs/MAP.md` § *Outside this map*
still says the dossier publishes at the root (herald Story 27.2 moved it under `/herald/` on 2026-10-08) and names
neither `docsite/` nor `docs-site/`. Herald's Story 43.7 (`pyforge-herald:HERALD-CAP-61`) names doctor 48.1 in its Deps: it
makes the generator read `sections:` and retires `site.yml`'s nav. **HARD boundaries:**
- The registry orders and never renders (AD-14): no file under `docsite/` or `docs-site/` changes here,
  `sidebar_from_map.py` and `site.yml` included; the `sections:` schema is additive and `schema_version` stays 1.
- `docs/MAP.md` is edited only outside the `docs-map:registry` markers; `docs-map-render` must leave it byte-identical.
- Every new finding is a WARN, never a FAIL, and no exit code moves (AD-2); the two existing `docs-map-hygiene` classes
  do not change.
- `pages-liveness` reads one public URL and the local git log: no `gh`, no GitHub API, no token, no fetch, no write
  (NFR-1); its one subprocess is `cli_bridge.run_git` (AD-5); not in `detectors-ci`, `doctor check`'s default set or
  `monitor`'s axes.
- No `sections:` row for a section that does not publish yet; no `blocked` key (neither story has a dependency; 48.1 is
  what herald's 43.7 depends on, not the reverse).

## Outcome

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (one registry orders the whole site, and a stale site tells on itself), via `bmad-spec` (DOCTOR-CAP-90 / FR-23, DOCTOR-CAP-91 / FR-24; AD-14 added), after herald's chain for the Pages redesign (DOCTOR-CAP-60 / DOCTOR-CAP-61, Epics 42 and 43) was minted the same day from the herald Dream's lead entry *the Pages deployment, redesigned* and the operator rulings of 2026-10-13 (`brainstorm-intent.md`).

## Requirements

- DOCTOR-CAP-90: one registry orders the whole Pages site
- DOCTOR-CAP-91: a stalled Pages deploy is named within a day
- DOCTOR-REQ-23 (FR-23): Doctor's `docs/map.yaml` shall order the whole Pages site as one registry. (spec-pyforge-doctor DOCTOR-CAP-90)
- DOCTOR-REQ-24 (FR-24): Doctor shall name a stalled Pages deploy within a day, from one HTTP request to the live Pages root. (spec-pyforge-doctor DOCTOR-CAP-91)

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-90, DOCTOR-CAP-91 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 48` (ledger key `epic-48`: done).
