---
id: 1
type: story
title: "duplicate and finished gates go"
parent: epic-duplicate-gates-go-and-the-rest-narrow
covers: [STEWRD-CAP-223]
after: []
refined: true
hitl: true
risk: medium
flag:
  key: pyforge.steward.narrowed_gates
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the duplicate and finished gates still run"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md"]
surface: ["src/shared/packages/pyforge-steward/**", "scripts/**", "tests/scripts/**", "pixi.toml", ".github/workflows/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# duplicate and finished gates go

## Description

Each duplicate or finished steward gate is removed, and no remaining caller still invokes it. This Story goes before gate switches.

A removed check that still has a caller leaves a silent hole, so this is medium risk.

## Requirements

- **STEWRD-CAP-223 — requirements check:** `platform_ci_test_requirements_check` shall no longer run.
- **STEWRD-CAP-223 — citation fold:** `cap_citation_check` shall fold into `ad_citation_check`.
- **STEWRD-CAP-223 — names fold:** `older_skill_name_check` shall fold into `canonical_names_check`.
- **STEWRD-CAP-223 — docs lanes:** The `docs-map-render-test` and `docs-gen-test` lanes shall no longer run.
- **STEWRD-CAP-223 — squash:** The `gh-pr-merge-squash` denial shall go by a patch the operator lands.
- **STEWRD-CAP-223 — v7 tests:** The three finished v7-move tests shall no longer run.
- **STEWRD-CAP-223 — import guard:** The 21 copies of the platform import guard shall go.
- **STEWRD-CAP-223 — import guard kept:** One canonical platform import guard shall stay.
- **STEWRD-CAP-223 — retro guard:** Five of the six CFE retro guard copies shall go.
- **STEWRD-CAP-223 — live reruns:** The 20 live reruns of registered detectors shall go.
- **STEWRD-CAP-223 — fixture tests:** The fixture tests of those detectors shall stay.
- **STEWRD-CAP-223 — caller:** IF a removed gate still has a caller, THEN the removal check shall fail and name that caller.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: narrowing the checks that remain, which Story 246.2 carries.
- Not in this Story: the receipt step, which Story 241.3 removes.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-223 requirements check | detectors-ci and CI | platform_ci_test_requirements_check does not run | meta-test |
| STEWRD-CAP-223 citation fold | a planted bad citation | ad_citation_check fails | unit test |
| STEWRD-CAP-223 names fold | a planted old skill name | canonical_names_check fails | unit test |
| STEWRD-CAP-223 docs lanes | the preflight lane list | the two docs lanes are absent | meta-test |
| STEWRD-CAP-223 squash | the roster after the operator patch | the squash denial is gone | read-through |
| STEWRD-CAP-223 v7 tests | the steward suite | the three finished tests are absent | meta-test |
| STEWRD-CAP-223 import guard | the platform import guard copies | the 21 copies are gone | meta-test |
| STEWRD-CAP-223 import guard kept | the platform import guard copies | one canonical guard remains | meta-test |
| STEWRD-CAP-223 retro guard | the CFE retro guard copies | one copy remains | meta-test |
| STEWRD-CAP-223 live reruns | detectors-ci | the 20 live reruns do not run | meta-test |
| STEWRD-CAP-223 fixture tests | the detector fixture tests | they still run | meta-test |
| STEWRD-CAP-223 caller | a leftover caller of a removed gate | the check fails and names it | unit test |
| STEWRD-CAP-223 flag states | `pyforge.steward.narrowed_gates` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` |

Verify:

- STEWRD-CAP-223 requirements check: given detectors-ci and CI, platform_ci_test_requirements_check does not run (meta-test).
- STEWRD-CAP-223 citation fold: given a planted bad citation, ad_citation_check fails (unit test).
- STEWRD-CAP-223 names fold: given a planted old skill name, canonical_names_check fails (unit test).
- STEWRD-CAP-223 docs lanes: given the preflight lane list, the two docs lanes are absent (meta-test).
- STEWRD-CAP-223 squash: given the roster after the operator patch, the squash denial is gone (read-through).
- STEWRD-CAP-223 v7 tests: given the steward suite, the three finished tests are absent (meta-test).
- STEWRD-CAP-223 import guard: given the platform import guard copies, the 21 copies are gone (meta-test).
- STEWRD-CAP-223 import guard kept: given the platform import guard copies, one canonical guard remains (meta-test).
- STEWRD-CAP-223 retro guard: given the CFE retro guard copies, one copy remains (meta-test).
- STEWRD-CAP-223 live reruns: given detectors-ci, the 20 live reruns do not run (meta-test).
- STEWRD-CAP-223 fixture tests: given the detector fixture tests, they still run (meta-test).
- STEWRD-CAP-223 caller: given a leftover caller of a removed gate, the check fails and names it (unit test).
- STEWRD-CAP-223 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_narrowed_gates_flag.py` runs `pyforge.steward.narrowed_gates` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-duplicate-gates-go-and-the-rest-narrow/epic-duplicate-gates-go-and-the-rest-narrow.md, Outcome
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-223
- dream — docs/dreams/pyforge-steward.md, 2026-12-30

## Notes

- Operator act: the operator lands the session-hook patch that removes the gh-pr-merge-squash denial.
- The policy enforcer map and team-memory enforcement lines follow each removal.
- This Story does not wait on Epic 245.
