---
type: epic
title: "Mason's skill cell is two skills, and the Guild answers `pyforge mason` (spec-pyforge-steward CAP-160..161)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-160, STEWRD-CAP-161]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason's skill cell is two skills, and the Guild answers `pyforge mason` (spec-pyforge-steward STEWRD-CAP-160..161)

## Description

Minted 2026-09-28 from the station Dream's entry of the same name — steward's two pieces of the operator's 2026-09-28
answers to the Mason Dream (`spec-pyforge-mason:MASON-CAP-29`, mason Epic 19). A new epic because Epic 71 decomposes a different
CAP. **HARD boundaries:** `conda-forge-expert` stays a required half of Mason's skill cell — never dropped from the check;
the front door (`pyforge-core`'s `dispatch.py`) is not changed, since it works as built; `pyforge-warden` stays out of the
Guild (its `osv-scanner` pin) and `pyforge-atlas` is not added here; recipe work stays in `-e local-recipes`. Story 72.2
waits on mason Story 19.1 (it would red the live roster before `.claude/skills/pyforge-mason/` exists): marshal's `Deps:`
parser is station-local, so its ledger key is minted `blocked` and the operator flips it (AGENTS.md § Known pitfalls;
the herald 27.5 precedent).

## Outcome

Minted 2026-09-28 from the station Dream's entry of the same name — steward's two pieces of the operator's 2026-09-28 answers to the Mason Dream (`spec-pyforge-mason:MASON-CAP-29`, mason Epic 19).

## Requirements

- STEWRD-CAP-160: Mason's five-tier skill cell counts only its own station `SKILL.md`
- STEWRD-CAP-161: the Guild environment answers `pyforge mason`

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-160, STEWRD-CAP-161 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 72` (ledger key `epic-72`: done).
