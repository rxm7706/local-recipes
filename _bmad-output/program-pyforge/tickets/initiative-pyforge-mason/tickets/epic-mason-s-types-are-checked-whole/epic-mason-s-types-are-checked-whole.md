---
type: epic
title: "Mason's types are checked whole (spec-pyforge-mason CAP-5)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason's types are checked whole (spec-pyforge-mason MASON-CAP-5)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "lets fix these - and leave no broken windows" (spec-pyforge-steward:STEWRD-CAP-183 and spec-pyforge-steward:STEWRD-CAP-185 still read ready though their stories landed; mason's hidden mypy errors in cli.py; three marshal deferred rows and DW-mason-37-2), then "should close these too" (remove `--doctor` and `mason doctor` now rather than after a release; regenerate the two compiled station skills). Four `[[tool.mypy.overrides]]` entries hid 28 type errors in four modules; the 2026-11-12 retro's action to fix them the next time `cli.py` was touched did not land.
**HARD boundaries:**
- No override is added and no `# type: ignore` hides an error; a hidden None becomes a refusal by an existing error or a narrowing the code proves.
- Exit codes and report fields do not move. No flag.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "lets fix these - and leave no broken windows" (spec-pyforge-steward:STEWRD-CAP-183 and spec-pyforge-steward:STEWRD-CAP-185 still read ready though their stories landed; mason's hidden mypy errors in cli.py; three marshal deferred rows and DW-mason-37-2), then "should close these too" (remove `--doctor` and `mason doctor` now rather than after a release; regenerate the two compiled station skills).

## Requirements

- MASON-CAP-5: the CLI shell and output contract

## Done when

- Every story of this epic is done and requirements MASON-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 47` (ledger key `epic-47`: done).
