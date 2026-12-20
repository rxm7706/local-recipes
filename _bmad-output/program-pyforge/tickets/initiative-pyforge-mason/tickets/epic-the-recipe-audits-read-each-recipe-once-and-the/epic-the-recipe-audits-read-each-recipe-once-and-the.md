---
type: epic
title: "The recipe audits read each recipe once, and the meta suite runs under xdist (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-mason
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The recipe audits read each recipe once, and the meta suite runs under xdist (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records). The PR lane of the CFE regression net is one pytest process, and four of its audits each parse every recipe with the pure-Python YAML loader.
**HARD boundaries:**
- Every audit judges the same files and reports the same findings; the parse audit keeps `yaml.safe_load` and checks the shared parse against it.
- The full net (`test-ci`) does not move. No flag, and no capability text of `spec-pyforge-mason` moves. The `conda-forge-expert` retro and CHANGELOG entry close the story.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records).

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 48` (ledger key `epic-48`: done).
