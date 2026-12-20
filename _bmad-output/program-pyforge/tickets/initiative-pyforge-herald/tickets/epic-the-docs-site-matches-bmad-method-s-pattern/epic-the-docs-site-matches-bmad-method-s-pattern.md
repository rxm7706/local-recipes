---
type: epic
title: "The docs site matches BMAD-METHOD's pattern (spec-pyforge-herald CAP-52)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-52, HERALD-REQ-29, HERALD-REQ-30, HERALD-REQ-31, HERALD-REQ-32, HERALD-REQ-33]
sources: []
companions: []
after: []
status: done
risk: low
---

# The docs site matches BMAD-METHOD's pattern (spec-pyforge-herald HERALD-CAP-52)

## Description

Minted 2026-09-27 from the station Dream's 2026-09-20 entry. The operator's ask (09:55Z) was to *"design our docs and docs deployment to GitHub Pages to match what BMAD-METHOD itself does, so that we can reuse their patterns, skills and workflows"*. The research is `research/docs-site-bmad-method-pattern-2026-09-20.md`, and its six decisions are D1–D6 on the Spec memlog; the operator's 2026-09-27 rulings on Pages URLs and `pr-preflight` cost are D7 and D8. A new epic, because Epic 26 is `done`. Epic 22 (HERALD-CAP-43..47, `done`) made the dossier the Pages root. This epic puts the docs shelf at the root and moves docsite's whole output under `/herald/`, with a redirect page at each HTML path it served at the root before (`/` excepted), which supersedes HERALD-CAP-44's root and path clauses. **Cross-station gate:** Story 27.5 is minted `blocked` until steward Story 71.2 (`spec-pyforge-steward:STEWRD-CAP-159`, "run the lanes CI would run, read from the workflow files") has landed; the operator flips it. It is a ledger gate because marshal's `Deps:` parser is station-local. **HARD boundaries:** no page under `docs/` moves or is renamed. A vendored upstream file is byte-identical to the recorded `bmad-code-org/BMAD-METHOD` commit or it is not vendored (re-vendor, never fork). `dashboard.yml` stays the only `actions/deploy-pages` caller and keeps its path, because steward's `tests/meta/test_invariants.py` and `src/platform/tests/test_console_parity_homes.py` read it. Nothing under `src/shared/packages/pyforge-doctor/` or another station's tree is edited: `docs/map.yaml` is doctor's registry, read and never written. A `pixi.toml` change is a hand edit, then `pixi lock` and the `environment.yaml` regeneration in the same PR, because the pre-shell hook refuses a live `pixi add`. Every PR carries the `maintenance` label.

## Outcome

Minted 2026-09-27 from the station Dream's 2026-09-20 entry.

## Requirements

- HERALD-CAP-52: the docs site matches BMAD-METHOD's pattern
- STEWRD-CAP-159: the preflight answers in under a minute
- HERALD-REQ-29 (FR-8.1): The docs site shall build the Diátaxis shelf in place, reading `docs/` through a symlink and moving no page ← HERALD-CAP-52
- HERALD-REQ-30 (FR-8.2): One workflow shall deploy a single Pages artifact that holds the docs site at the root, herald under `/herald/` and dashboards under `/dashboard/` ← HERALD-CAP-52
- HERALD-REQ-31 (FR-8.3): The docs site shall generate its sidebar from `docs/map.yaml`, listing every mapped page once, in map order ← HERALD-CAP-52
- HERALD-REQ-32 (FR-8.4): The pull-request build and `pr-preflight` shall run upstream's link and sidebar validators unchanged over the docs, and fail on a finding ← HERALD-CAP-52
- HERALD-REQ-33 (FR-8.5): `pr-preflight` shall run `pages-check` only when a diff touches the Pages workflow's own paths ← HERALD-CAP-52

## Done when

- Every story of this epic is done and requirements HERALD-CAP-52 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 27` (ledger key `epic-27`: done).
