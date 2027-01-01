---
id: 3
type: story
title: "deck facts are derived once per test run"
parent: epic-herald-renders-derived-pages-at-build-time
covers: [HERALD-CAP-69]
after: [2]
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
context: ["docs/dreams/pyforge-herald.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md"]
surface: ["src/shared/packages/pyforge-herald/**", "scripts/docs_roadmap.py", "scripts/deck_facts.py", "docs-site/**", "docs/reference/roadmap.md", ".github/workflows/pages.yml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/test-architecture.md"]
---

# deck facts are derived once per test run

## Description

Herald derives deck facts once per test run. The tests that check derivation from live sources still pass.

## Requirements

- **HERALD-CAP-69 — once:** WHEN a test run derives deck facts, Herald shall derive them once for that run.
- **HERALD-CAP-69 — live:** WHEN a test checks derivation from live sources, that test shall still pass.
- **HERALD-CAP-69 — flag:** WHILE `pyforge.herald.gate.roadmap` is off, deck facts shall stay hand-kept.

## Invariants & Boundaries

- Must not change: the Pages deploy.
- Not in this Story: Stories 77.1 and 77.2, which are done.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| HERALD-CAP-69 once | one test run | deck facts are derived once | unit test |
| HERALD-CAP-69 live | a live-source derivation test | the test passes | unit test |
| HERALD-CAP-69 flag | the flag off | deck facts stay hand-kept | unit test |

Verify:

- HERALD-CAP-69 once: given one test run, deck facts are derived once (unit test).
- HERALD-CAP-69 live: given a live-source derivation test, the test passes (unit test).
- HERALD-CAP-69 flag: given the flag off, deck facts stay hand-kept (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-derived-pages-at-build-time/epic-herald-renders-derived-pages-at-build-time.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, HERALD-CAP-69
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Decision: 2026-12-31 — Wave 4 step 4a. Herald Story 77.3. It may land beside marshal Story 146.1.
- Waits on steward Story 248.1. That wait is a Note, not an `after` id.
