---
type: epic
title: "The CI live demo retires to the archive once a ship records itself locally"
parent: initiative-pyforge-herald
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The CI live demo retires to the archive once a ship records itself locally

## Description

Minted 2026-10-10 from the station Dream's Realization log entry of the same date (live demo archive): the operator's
ruling "Archive after 19.2". One `fix` story, no CAP, no flag. It runs after Story 19.2 lands. Epic 19 closes then, and
its HARD boundary (`herald-live-demo.yml` stays disabled) binds Epic 19's own stories, so the archive opens this epic.
**HARD boundaries:**
- Nothing is deleted: the workflow moves by `git mv` into `archive/.github/workflows/`, byte-identical (CHAIN-STANDARD
  §11).
- No workflow is enabled, rewritten or added, and no GitHub setting changes.
- Herald's webhook, host, caller and scheduler behaviour does not change: inside the package, only docs, docstrings and
  comments move.
- Historical planning files, the Dreams' dated entries and `pixi.toml`'s dated 2026-08-21 `requires-pixi` comment keep
  their mentions.

## Outcome

Minted 2026-10-10 from the station Dream's Realization log entry of the same date (live demo archive): the operator's ruling "Archive after 19.2".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 36` (ledger key `epic-36`: done).
