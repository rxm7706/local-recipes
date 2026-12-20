---
type: epic
title: "The preflight never runs two docs-site lanes at once (fix under spec-pyforge-steward CAP-159; no CAP)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight never runs two docs-site lanes at once (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)

## Description

Minted 2026-10-15 from the station Dream's Realization log entry of the same date (the preflight runs two docs-site
lanes at once). A full-scope `pr-preflight` ran `docs-site-install` (`npm ci`, which deletes and reinstalls
`docs-site/node_modules`) beside `pyforge-herald-test`, whose built-site tests run `astro build` in `docs-site/` and
rewrite `docs-site/public/`; two herald tests failed with `[UNRESOLVED_ENTRY] Cannot resolve entry module
astro/entrypoints/prerender`, and the suite alone passed 2058. A defect against STEWRD-CAP-159's "concurrent lanes share no
mutable state", so no CAP is minted; a new epic because Epics 71, 88, 90 and 104 are `done` and Epic 103's theme is
reports. **HARD boundaries:**
- A fix: no CAP, no FR, no flag (`spec-feature-flag-governance` Q1), no `SPEC.md` change.
- The lanes CI's rules select, the journal's keys, the exit codes, `pixi.toml` and the pre-push hook do not change.
  The one workflow edit is Story 98.1's rule: `pyforge-station-tests.yml`'s steward job runs when the `docs-site/`
  scripts and `src/lib/` modules its new meta test reads change.
- One declared set names the docs-site lanes, and a steward test derives it from `pixi.toml`, the docs-site scripts'
  imports and herald's tests. Lanes outside the set keep their concurrency.

## Outcome

Minted 2026-10-15 from the station Dream's Realization log entry of the same date (the preflight runs two docs-site lanes at once).

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 105` (ledger key `epic-105`: done).
