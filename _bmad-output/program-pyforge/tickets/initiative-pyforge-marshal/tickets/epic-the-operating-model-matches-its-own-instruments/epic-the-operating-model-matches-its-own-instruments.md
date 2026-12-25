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

**Goal:** `spec-fleet-consistency-standard` CAP-1..CAP-6 — the standard that defines the
Dream-to-Code model is BMAD 6.12-accurate and derives what it can (MARSHL-CAP-107), the fleet speaks one
test-suite vocabulary (MARSHL-CAP-108), no artifact survives that the toolchain no longer produces
(MARSHL-CAP-109), dated artifacts are machine-classifiable (MARSHL-CAP-110), every package's declared Python floor
is the floor its environment installs (MARSHL-CAP-111), and a detector fails when a governance document
references something that no longer exists (MARSHL-CAP-112). Dream `docs/dreams/pyforge-marshal.md`
§ *The frontier — Fleet consistency standard*. Companion `_bmad-output/EXEMPLAR-STANDARD.md`.
**HARD boundaries:** `EXEMPLAR-STANDARD.md` keeps its path — `pixi.toml`'s `dream-chain`
detector names it as its `Contract:` and 33 files reference it, so it is rewritten in place,
never deleted. `AGENTS.md` is written only through `bmad-project-context`; its managed block is
replaced on refresh, so a hand-edit inside it is destroyed. The spec-surface baseline re-stamp
runs after every file move and after `git add`, never before. No station's own suite may be red
at any story boundary. Coverage floors are seeded from measurement, never asserted — and the
coverage gate itself is `spec-pyforge-testing-charter` TEST-CAP-4's capability, amended here, not
re-minted.

## Outcome

Goal: `spec-fleet-consistency-standard` CAP-1..CAP-6 — the standard that defines the Dream-to-Code model is BMAD 6.12-accurate and derives what it can (MARSHL-CAP-107), the fleet speaks one test-suite vocabulary (MARSHL-CAP-108), no artifact survives that the toolchain no longer produces (MARSHL-CAP-109), dated artifacts are machine-classifiable (MARSHL-CAP-110), every package's declared Python floor is the floor its environment installs (MARSHL-CAP-111), and a detector fails when a governance document references something that no longer exists (MARSHL-CAP-112).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 32` (ledger key `epic-32`: done).
- Retrospective: epic-the-operating-model-matches-its-own-instruments-retrospective.md
