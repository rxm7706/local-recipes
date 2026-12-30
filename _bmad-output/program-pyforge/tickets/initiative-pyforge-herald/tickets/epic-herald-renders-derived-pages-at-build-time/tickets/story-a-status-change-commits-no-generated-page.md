---
id: 1
type: story
title: "a status change commits no generated page"
parent: epic-herald-renders-derived-pages-at-build-time
covers: [HERALD-CAP-69]
after: []
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.herald.gate.roadmap
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "a status change still regenerates the tracked roadmap"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-herald.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md"]
surface: ["src/shared/packages/pyforge-herald/**", "scripts/docs_roadmap.py", "scripts/deck_facts.py", "docs-site/**", "docs/reference/roadmap.md", ".github/workflows/pages.yml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/test-architecture.md"]
---

# a status change commits no generated page

## Description

A Story status change touches no roadmap file, and the built site shows the new status.

A stale built roadmap misleads every reader of the site, so this is medium risk.

## Requirements

- **HERALD-CAP-69 — status:** WHEN a Story's status changes, the change shall touch no tracked roadmap file.
- **HERALD-CAP-69 — build:** WHEN the Pages site builds, it shall render the current roadmap.
- **HERALD-CAP-69 — demand:** WHEN a reader asks for the roadmap on demand, herald shall render the current roadmap.
- **HERALD-CAP-69 — pages:** The Pages build shall run on `push` to `main`.
- **HERALD-CAP-69 — docs-site:** WHEN a pull request changes `docs-site/**`, the Pages build shall run on that pull request.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: dossier statuses and deck facts, which Story 77.2 carries.
- Non-goal: Changing the Pages deploy.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| HERALD-CAP-69 status | a Story status change | no tracked roadmap file changes | meta-test |
| HERALD-CAP-69 build | a Pages build after a status change | the built site shows the new status | unit test |
| HERALD-CAP-69 demand | an on-demand roadmap render | the current status is shown | unit test |
| HERALD-CAP-69 pages | the Pages workflow | it runs on push to main | meta-test |
| HERALD-CAP-69 docs-site | a pull request that changes docs-site | the Pages build runs | meta-test |
| HERALD-CAP-69 flag states | `pyforge.herald.gate.roadmap` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` |

Verify:

- HERALD-CAP-69 status: given a Story status change, no tracked roadmap file changes (meta-test).
- HERALD-CAP-69 build: given a Pages build after a status change, the built site shows the new status (unit test).
- HERALD-CAP-69 demand: given an on-demand roadmap render, the current status is shown (unit test).
- HERALD-CAP-69 pages: given the Pages workflow, it runs on push to main (meta-test).
- HERALD-CAP-69 docs-site: given a pull request that changes docs-site, the Pages build runs (meta-test).
- HERALD-CAP-69 flag states: `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` runs `pyforge.herald.gate.roadmap` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, HERALD-CAP-69
- dream — docs/dreams/pyforge-herald.md, 2026-12-30

## Notes

- This Story does not wait on steward Epic 241.
- This Story does not wait on doctor Story 96.4. The page render starts in Wave 1.
- Epic 245 later puts the roadmap render behind `pyforge.herald.gate.roadmap`.
