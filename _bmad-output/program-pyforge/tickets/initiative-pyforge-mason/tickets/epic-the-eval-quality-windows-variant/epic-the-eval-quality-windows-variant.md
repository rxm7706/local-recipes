---
type: epic
title: "The eval-quality Windows variant (spec-bmad-suite-lifecycle CAP-7 relay)"
parent: initiative-pyforge-mason
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The eval-quality Windows variant (spec-bmad-suite-lifecycle CAP-7 relay)

## Description

**Spec binding.** The mason-side relay of `spec-bmad-suite-lifecycle` CAP-7 / the channel-product
hole #2 (2026-09-05): `bmad-eval-quality` ships only the `__unix` noarch variant, so win-64 is
excluded and the pixi pin sits in the linux-64 / osx-arm64 target tables. **HARD boundaries:**
the recipe goes through `conda-forge-expert` (Rule 1) and the effort ends with a CFE retro
(Rule 2); the commit pin `0.2.0.dev0 @ 3172162f` does not move here; `anaconda upload` is the
operator's step.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
