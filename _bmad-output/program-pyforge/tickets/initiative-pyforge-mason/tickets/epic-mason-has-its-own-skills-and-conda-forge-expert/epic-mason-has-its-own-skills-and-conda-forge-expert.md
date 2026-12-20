---
type: epic
title: "Mason has its own skills, and conda-forge-expert is one of them (spec-pyforge-mason CAP-29)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-29, MASON-REQ-51, MASON-CAP-20, MASON-CAP-26]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason has its own skills, and conda-forge-expert is one of them (spec-pyforge-mason MASON-CAP-29)

## Description

Minted 2026-09-28 from the station Dream's 2026-09-27 entry of the same name and the operator's four answers of 2026-09-28
(A-only until the cutover flip; all four skills; the station skill SKF-compiled; the five-tier cell requires both).
**HARD boundaries:** `conda-forge-expert` is never replaced, forked or demoted, and no Mason skill restates a CFE gotcha or
recipe workflow — Epic 11's rule holds, since nothing here supersedes CFE; no implementation commit writes the CFE surface
(AD-15) — the only CFE edit is Story 19.5's `retro(cfe):` commit; `.claude/skills/pyforge-mason/` exists under `AGENTS.md`
§ Policy's dated `A-only` exception until `pyforge.cutover_root` flips to `foundry`; `docs/foundry/frames/**` is B's and is
not edited (the Mason Frame's "Do not SKF-compile" line is an operator-owned B-side follow-up). The five-tier rule
(`spec-pyforge-steward:STEWRD-CAP-160`, Story 72.2) and the Guild environment's `pyforge mason` (`spec-pyforge-steward:STEWRD-CAP-161`, Story 72.1) are
steward's. The Deps are serial: each story lands on the last, since they share the mason skill meta-test and
`docs/reference/skills-catalog.md`.

## Outcome

Minted 2026-09-28 from the station Dream's 2026-09-27 entry of the same name and the operator's four answers of 2026-09-28 (A-only until the cutover flip; all four skills; the station skill SKF-compiled; the five-tier cell requires both).

## Requirements

- MASON-CAP-29: Mason has its own skills, and `conda-forge-expert` is one of them
- MASON-REQ-51 (FR-51): Mason shall give an agent six skills: the station skill `pyforge-mason`, two craft skills, two campaign skills and `conda-forge-expert`, the recipe skill. ← MASON-CAP-29
- MASON-CAP-20: Refresh, platform expansion and failure remediation shall run as parameterized waves.
- MASON-CAP-26: Every conda-forge effort shall end with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry.

## Done when

- Every story of this epic is done and requirements MASON-CAP-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 19` (ledger key `epic-19`: done).
- Validated 2026-12-17 (the chain-currency sweep, arch -> epics) against the architecture of that day, which moves no AD: MASON-CAP-29 now names `.agents/skills/` for the station skill and for `conda-forge-expert` (the lead session's decision of 2026-12-12), and the PRD and architecture were restated where they named the old path. The requirement line of this epic holds as written. `tickets.py status` on `initiative-pyforge-mason` exits 0 (155 tickets, 149 done).
