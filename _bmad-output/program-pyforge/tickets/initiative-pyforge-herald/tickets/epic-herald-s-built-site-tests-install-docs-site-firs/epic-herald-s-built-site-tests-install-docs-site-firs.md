---
type: epic
title: "Herald's built-site tests install docs-site first, in preflight and CI (fix under spec-pyforge-herald CAP-61; no CAP)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-61]
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald's built-site tests install docs-site first, in preflight and CI (fix under spec-pyforge-herald HERALD-CAP-61; no CAP)

## Description

Minted and fixed 2026-10-16 from the station Dream's Realization log entry of the same date (the built-site tests skip
silently), which steward Story 105.1 named as residual risk. A herald-only diff selects herald's suite in
`pr-preflight` but not `docs-site-install`, and CI's herald job never installs docs-site, so the 25 tests behind
`needs_astro` skipped on every fresh worktree and every runner, and HERALD-CAP-61's "`pyforge-herald-test` is green" held
nothing about the built site. **HARD boundaries:**
- A fix: no CAP, no FR, no flag (`spec-feature-flag-governance` Q1), no `SPEC.md` change.
- A task-graph change: `pixi.lock` and `environment.yaml` do not change; no package joins an environment.
- `pyforge-herald-test`, `pyforge-station-tests` and the SBOM laptop gate stay free of the `site` environment and npm
  (fnd:CUTOVR-CAP-13; the operator's ruling on the independent review, 2026-10-16).
- The coverage gate's task takes no install dependency (its lane can be selected without the install's).
- 105.1's docs-site set and meta test stay exact.

## Outcome

Minted and fixed 2026-10-16 from the station Dream's Realization log entry of the same date (the built-site tests skip silently), which steward Story 105.1 named as residual risk.

## Requirements

- HERALD-CAP-61: one generator renders the whole Pages site

## Done when

- Every story of this epic is done and requirements HERALD-CAP-61 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 45` (ledger key `epic-45`: done).
