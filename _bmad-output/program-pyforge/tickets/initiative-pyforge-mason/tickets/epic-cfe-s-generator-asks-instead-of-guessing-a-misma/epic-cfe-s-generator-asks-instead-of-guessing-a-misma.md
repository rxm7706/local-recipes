---
type: epic
title: "CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest (spec-pyforge-mason CAP-33)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-33, MASON-REQ-55]
sources: []
companions: []
after: []
status: done
risk: low
---

# CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest (spec-pyforge-mason MASON-CAP-33)

## Description

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day. A
capability-by-capability comparison found that Mason and CFE already do almost everything `OT-FT-CDO/auto-recipe`
does, so auto-recipe retires, and the three things they lack come into CFE: a Decided/Ambiguous contract, a
licence-semantics check and a negative corpus. The operator owns that GitHub org, so code may be ported from
`auto-recipe@8b53eda`, with a provenance line in each file that carries ported code. The stories run in order: 23.2 uses
23.1's check, and 23.3 pins 23.1's and 22.2's refusals. **HARD boundaries:**
- Each story goes through `conda-forge-expert` (Rule 1).
- Each story's code, tests, fixtures, `CHANGELOG.md` entry and version carriers land in its own `retro(cfe):` commit
  (Rule 2; the Story 16.3 and 22.2 path).
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`, and none edits `recipes/**`.
- No staged-recipes, feedstock or upstream PR is opened.
- The unattended trigger layer (issue to draft PR, PR watcher, LLM fix loop) and the MCP `generate_recipe_from_pypi`
  grayskull path are out of scope.
- 23.1 and 23.3 are `flag-exempt: detector-or-gate`; 23.2 is a fix and carries no flag (`spec-feature-flag-governance`
  MASON-CAP-1, Q1/Q2).

## Outcome

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day.

## Requirements

- MASON-CAP-33: CFE's generator asks instead of guessing, a mismatched copyleft licence is refused, and a negative corpus keeps each check honest
- MASON-REQ-55 (FR-55): CFE shall ask instead of guessing at six generator guess points, refuse a mismatched copyleft licence and keep a negative corpus proving each check. ← MASON-CAP-33

## Done when

- Every story of this epic is done and requirements MASON-CAP-33 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 23` (ledger key `epic-23`: done).
- Decision: 2026-12-18 (mason Story 52.2, `tickets.py status` `undeclared_after`): Story 23.3 waits on Story 22.2, so this Epic waits on Epic 22 in the initiative's `tickets.toml`, with `needs` naming both Stories.
