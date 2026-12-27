---
type: epic
title: "The atlas's dependency graph and bot health read the conda-forge bot's split repos (fix under spec-pyforge-mason CAP-24)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-24]
sources: []
companions: []
after: []
status: done
risk: low
---

# The atlas's dependency graph and bot health read the conda-forge bot's split repos (fix under spec-pyforge-mason MASON-CAP-24)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date, on a `pr-preflight` failure two worktrees hit that
day: `test_atlas_clis_smoke.py::test_whodepends_reverse_json` found no row, because the `dependencies` table was empty in
every local `conda_forge_atlas.db`. GitHub now redirects `regro/cf-graph-countyfair` to `conda-forge/conda-forge-bot-data`,
which holds none of the bot's graph; CFE's atlas phases still downloaded it, and Phase J committed an empty table. The
fix was implemented before the chain was written, so the story is minted at `done`, as Stories 24.1 and 26.2 were
(operator ruling 2026-09-29). **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, docs, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2).
- `.claude/skills/conda-forge-expert/` only: no `src/shared/packages/` (pyforge-atlas keeps its own reader),
  `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 34.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date, on a `pr-preflight` failure two worktrees hit that day: `test_atlas_clis_smoke.py::test_whodepends_reverse_json` found no row, because the `dependencies` table was empty in every local `conda_forge_atlas.db`.

## Requirements

- MASON-CAP-24: atlas intelligence

## Done when

- Every story of this epic is done and requirements MASON-CAP-24 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 34` (ledger key `epic-34`: done).
