---
type: epic
title: "The operating model matches its own instruments"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-107, MARSHL-CAP-111, MARSHL-CAP-110, MARSHL-CAP-109, MARSHL-CAP-108, TEST-CAP-4]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The operating model matches its own instruments

## Description

Dream `docs/dreams/pyforge-marshal.md` § *The frontier — Fleet consistency standard*. Companion
`_bmad-output/EXEMPLAR-STANDARD.md`. **HARD boundaries:** `EXEMPLAR-STANDARD.md` keeps its path — `pixi.toml`'s
`dream-chain` detector names it as its `Contract:` and 33 files reference it, so it is rewritten in place, never
deleted. `AGENTS.md` is written only through `bmad-project-context`; its managed block is replaced on refresh, so
a hand-edit inside it is destroyed. The spec-surface baseline re-stamp runs after every file move and after `git
add`, never before. No station's own suite may be red at any story boundary. Coverage floors are seeded from
measurement, never asserted — and the coverage gate itself is `spec-pyforge-testing-charter` TEST-CAP-4's
capability, amended here, not re-minted.

## Outcome


## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Retrospective: epic-the-operating-model-matches-its-own-instruments-retrospective.md
