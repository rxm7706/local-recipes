---
type: epic
title: "Mason's cutover seam: the native factory-island build is a capability, and conda-forge-expert waits for its own Spec (spec-pyforge-mason CAP-36)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-19, MASON-CAP-21, MASON-CAP-36, MASON-REQ-58, MASON-CAP-25, MASON-CAP-26]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Mason's cutover seam: the native factory-island build is a capability, and conda-forge-expert waits for its own Spec (spec-pyforge-mason MASON-CAP-36)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date and the operator's rulings of 2026-11-10. Steward Story
44.7 wired `mason recipe build factory/recipes/<r>` into the package on 2026-09-13 as Mason's half of
spec-python-foundry-cutover:CUTOVR-CAP-4, and no mason capability carried it; MASON-CAP-36 does now, native-only. Ruling 3 of "Accept
all" keeps conda-forge-expert `A-only` until its own Spec Story after the flip; Story 39.2 is that Story, the expiry
`mason:39.2` of the conda-forge-expert ledger rows, minted `blocked` ("Accept all, run mint"). **HARD boundaries:**
- No new flag, global knob, exception class or subprocess call site.
- `--docker` on a factory path stays as recorded, a deferred row (operator ruling 2026-11-10).
- Mason reads no `pyforge.cutover_root`; its ship and submit root waits for steward Story 44.8.
- No kill switch is added for MASON-CAP-36: a deferred row (operator ruling 2026-11-10).
- Story 39.2 specs nothing in this PR and is never dispatched until the operator flips its ledger key.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date and the operator's rulings of 2026-11-10.

## Requirements

- MASON-CAP-19: Every local recipe shall carry the `cfe-*` block, stripped on push.
- MASON-CAP-21: `failure-catalog.yaml` shall derive from SKILL.md gotchas with greppable signatures and `enforced_by:` pointers.
- MASON-CAP-36: `mason recipe build` shall build a factory-island recipe, named `factory/recipes/<r>` or `./factory/recipes/<r>`, natively from either root.
- CUTOVR-CAP-4: Recipe work shall run from `factory/` with its own `pixi.toml` and lock and a recipes-only CI.
- MASON-REQ-58 (FR-58): `mason recipe build factory/recipes/<r>` shall build a factory-island recipe with the native build. ← MASON-CAP-36
- MASON-CAP-25: `conda_forge_server.py` shall expose recipe-authoring, atlas and scanning tools to agent sessions.
- MASON-CAP-26: Every conda-forge effort shall end with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry.

## Done when

- Every story of this epic is done and requirements MASON-CAP-19, MASON-CAP-21, MASON-CAP-36 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: in-progress).
