---
id: 2
type: story
title: "remaining checks judge only what they need"
parent: epic-duplicate-gates-go-and-the-rest-narrow
covers: [STEWRD-CAP-223]
after: [1]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.steward.narrowed_gates
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the remaining checks keep their earlier reach"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/**", "tests/scripts/**", "pixi.toml", ".github/workflows/**", "docs/governance/**", "docs/reference/skills-catalog.md", "docs/reference/library-llms-full.md", "docs/reference/bmad-estate-llms-full.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# remaining checks judge only what they need

## Description

Each remaining steward check judges only the change it is meant to judge, and still fails on a planted defect inside that scope.

A check that still judges the whole tree recreates merge conflicts, so this is medium risk.

## Requirements

- **STEWRD-CAP-223 — fan-out:** Live-tree CI fan-out shall run only the stations whose declared trigger inputs changed.
- **STEWRD-CAP-223 — citations:** Citation checks shall judge only the citations a branch adds.
- **STEWRD-CAP-223 — clean:** `workspace clean` shall skip empty and dirty worktrees.
- **STEWRD-CAP-223 — catalogs:** Shared catalogs shall derive their version cells.
- **STEWRD-CAP-223 — budget:** A missing preflight budget row shall be allowed.
- **STEWRD-CAP-223 — meta:** Cross-station meta-tests shall move their foreign inputs into fixtures.
- **STEWRD-CAP-223 — planted:** IF a narrowed check meets a planted defect inside its scope, THEN that check shall fail.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: removing duplicate gates, which Story 246.1 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-223 fan-out | a change that touches one station | only that station's live-tree jobs run | meta-test |
| STEWRD-CAP-223 citations | a branch that adds one bad citation | the citation check fails | unit test |
| STEWRD-CAP-223 clean | an empty worktree and a dirty worktree | both are skipped | unit test |
| STEWRD-CAP-223 catalogs | a catalog page | version cells are derived | meta-test |
| STEWRD-CAP-223 budget | a missing preflight budget row | the budget check passes | unit test |
| STEWRD-CAP-223 meta | a cross-station meta-test | foreign inputs come from fixtures | meta-test |
| STEWRD-CAP-223 planted | a planted defect inside a narrowed check's scope | that check fails | unit test |
| STEWRD-CAP-223 flag states | `pyforge.steward.narrowed_gates` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` |

Verify:

- STEWRD-CAP-223 fan-out: given a change that touches one station, only that station's live-tree jobs run (meta-test).
- STEWRD-CAP-223 citations: given a branch that adds one bad citation, the citation check fails (unit test).
- STEWRD-CAP-223 clean: given an empty worktree and a dirty worktree, both are skipped (unit test).
- STEWRD-CAP-223 catalogs: given a catalog page, version cells are derived (meta-test).
- STEWRD-CAP-223 budget: given a missing preflight budget row, the budget check passes (unit test).
- STEWRD-CAP-223 meta: given a cross-station meta-test, foreign inputs come from fixtures (meta-test).
- STEWRD-CAP-223 planted: given a planted defect inside a narrowed check's scope, that check fails (unit test).
- STEWRD-CAP-223 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` runs `pyforge.steward.narrowed_gates` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-223
- dream — docs/dreams/pyforge-steward.md, 2026-12-30

## Notes

- This Story follows 246.1, so remaining checks narrow only after duplicate gates are gone.
