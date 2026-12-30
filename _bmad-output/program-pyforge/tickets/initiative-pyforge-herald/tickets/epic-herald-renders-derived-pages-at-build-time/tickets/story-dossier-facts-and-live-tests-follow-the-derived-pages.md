---
id: 2
type: story
title: "dossier facts and live tests follow the derived pages"
parent: epic-herald-renders-derived-pages-at-build-time
covers: [HERALD-CAP-69]
after: [1]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.herald.gate.roadmap
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "dossier statuses and deck facts stay hand-kept"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-herald.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md"]
surface: ["src/shared/packages/pyforge-herald/**", "scripts/docs_roadmap.py", "scripts/deck_facts.py", "docs-site/**", "docs/reference/roadmap.md", ".github/workflows/pages.yml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/test-architecture.md"]
---

# dossier facts and live tests follow the derived pages

## Description

Retiring a capability needs no dossier edit, and herald's live-tree tests read the derived pages. A second docs-site build in the same tree does not reinstall.

A dossier that still needs a hand edit recreates merge conflicts, so this is medium risk.

## Requirements

- **HERALD-CAP-69 — dossier:** WHEN a capability retires, the change shall need no dossier edit.
- **HERALD-CAP-69 — facts:** Dossier statuses and deck facts shall be derived at build time.
- **HERALD-CAP-69 — stamps:** Content-hash stamps shall stay only on exported artifacts.
- **HERALD-CAP-69 — deck:** Deck refresh shall run on a schedule.
- **HERALD-CAP-69 — retired:** The deck test shall drop `retired-cap`.
- **HERALD-CAP-69 — install:** WHEN a second docs-site build runs in the same tree and the install matches the lockfile, the build shall skip `npm ci`.
- **HERALD-CAP-69 — live:** Herald's live-tree tests shall read the new formats.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the roadmap render, which Story 77.1 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| HERALD-CAP-69 dossier | a retired capability | no dossier edit is required | meta-test |
| HERALD-CAP-69 facts | a Pages build | dossier statuses and deck facts match the live sources | unit test |
| HERALD-CAP-69 stamps | an exported artifact | the content-hash stamp is present | meta-test |
| HERALD-CAP-69 deck | the Pages workflow | deck refresh runs on schedule | meta-test |
| HERALD-CAP-69 retired | the deck test | retired-cap is absent | meta-test |
| HERALD-CAP-69 install | a second docs-site build with a matching lockfile | npm ci does not run | unit test |
| HERALD-CAP-69 live | herald's live-tree tests | they read the new formats | unit test |
| HERALD-CAP-69 flag states | `pyforge.herald.gate.roadmap` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` |

Verify:

- HERALD-CAP-69 dossier: given a retired capability, no dossier edit is required (meta-test).
- HERALD-CAP-69 facts: given a Pages build, dossier statuses and deck facts match the live sources (unit test).
- HERALD-CAP-69 stamps: given an exported artifact, the content-hash stamp is present (meta-test).
- HERALD-CAP-69 deck: given the Pages workflow, deck refresh runs on schedule (meta-test).
- HERALD-CAP-69 retired: given the deck test, retired-cap is absent (meta-test).
- HERALD-CAP-69 install: given a second docs-site build with a matching lockfile, npm ci does not run (unit test).
- HERALD-CAP-69 live: given herald's live-tree tests, they read the new formats (unit test).
- HERALD-CAP-69 flag states: `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` runs `pyforge.herald.gate.roadmap` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, HERALD-CAP-69
- dream — docs/dreams/pyforge-herald.md, 2026-12-30

## Notes

- This Story follows 77.1, because live tests read the derived roadmap first.
- This Story does not wait on doctor Story 96.4. The derived-page work starts in Wave 1.
- Epic 245 later puts the roadmap render behind `pyforge.herald.gate.roadmap`.
