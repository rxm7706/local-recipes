---
type: epic
title: "pwndbg's pip check holds: a local pwntools carries the upstream unicorn fix (fix under spec-pyforge-mason CAP-18 and CAP-23)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-18, MASON-CAP-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# pwndbg's pip check holds: a local pwntools carries the upstream unicorn fix (fix under spec-pyforge-mason MASON-CAP-18 and MASON-CAP-23)

## Description

Minted 2026-10-12 from the station Dream's entry of the same name, on the operator's rulings of that day ("Fix the
unicorn conflict"; "Backport #2721 locally (Recommended)"). `recipes/pwndbg` landed in PR #2168 with `pip_check: false`,
because pwndbg 2026.09.15 needs `unicorn>=2.1.4` and pwntools 4.15.0 excludes 2.1.3 and 2.1.4. pwntools fixed that on
its `stable` branch (Gallopsled/pwntools#2721) but has not released it. **HARD boundaries:**
- 29.1 touches `recipes/pwntools/**` (new), `recipes/pwndbg/**`, the `context.python_min` line of `recipes/niche-elf`
  and `recipes/gdb-pt-dump` (pwndbg's local prerequisites, both below conda-forge's 3.11 floor), and the CFE retro
  surface in its own `retro(cfe):` commit.
- Local only. A green local build on linux-64 ends the story. No feedstock, staged-recipes or upstream PR is opened
  without an explicit ask.
- `recipes/pwntools/meta.yaml` stays a verbatim copy of the feedstock's. Only the v1 `recipe.yaml` carries the patch.
- No `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock` file changes.
- 29.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same name, on the operator's rulings of that day ("Fix the unicorn conflict"; "Backport #2721 locally (Recommended)").

## Requirements

- MASON-CAP-18: the local mirror as source of truth
- MASON-CAP-23: recipe lifecycle machinery

## Done when

- Every story of this epic is done and requirements MASON-CAP-18, MASON-CAP-23 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
