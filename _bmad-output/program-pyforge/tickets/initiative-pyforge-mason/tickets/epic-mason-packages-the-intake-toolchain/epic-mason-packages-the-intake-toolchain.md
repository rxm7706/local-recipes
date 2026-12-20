---
type: epic
title: "Mason packages the intake toolchain (spec-pyforge-mason CAP-31)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-31, MASON-REQ-53]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason packages the intake toolchain (spec-pyforge-mason MASON-CAP-31)

## Description

Minted 2026-09-28 from the station Dream's entry *Mason packages the intake toolchain* and the operator's ruling of that
date at the triage of three intakes: package all five tools. Packaging is not adopting. Warden adopts `git-pkgs`, `forge`
and `opengrep`; Atlas adopts `git-pkgs`; Herald adopts `pptxgenjs-plus-jsx`; `gitgres` stays a design reference that
nothing in the platform loads. Other stations mint rows blocked on mason 21.1 (atlas) and 21.4 (warden) and reference
21.5 (herald). The five stories are independent. **HARD boundaries:**
- Each recipe goes through `conda-forge-expert` (Rule 1).
- A green local build on linux-64 ends each story. No staged-recipes, feedstock or upstream PR is opened without an
  explicit ask.
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2). No other
  commit touches the CFE surface.
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`: packaging is not adopting.
- `gitgres` never builds against PostgreSQL 18 (fnd:CUTOVR-CAP-12).
- Every story is `flag-exempt: recipe-build` (`spec-feature-flag-governance` FTFLAG-CAP-1, Q2).

## Outcome

Minted 2026-09-28 from the station Dream's entry *Mason packages the intake toolchain* and the operator's ruling of that date at the triage of three intakes: package all five tools.

## Requirements

- MASON-CAP-31: Mason packages the intake toolchain: `git-pkgs`, `forge`, `gitgres`, `opengrep` and `pptxgenjs-plus-jsx`
- MASON-REQ-53 (FR-53): Mason shall package `git-pkgs`, `forge`, `gitgres`, `opengrep` and `pptxgenjs-plus-jsx` as local conda recipes that each build green on linux-64. ← MASON-CAP-31

## Done when

- Every story of this epic is done and requirements MASON-CAP-31 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 21` (ledger key `epic-21`: done).
