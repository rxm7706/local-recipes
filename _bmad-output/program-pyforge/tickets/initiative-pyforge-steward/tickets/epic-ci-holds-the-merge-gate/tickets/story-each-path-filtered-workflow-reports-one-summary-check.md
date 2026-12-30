---
id: 1
type: story
title: "each path-filtered workflow reports one summary check"
parent: epic-ci-holds-the-merge-gate
covers: [STEWRD-CAP-218]
after: []
refined: true
hitl: true
risk: high
flag:
  key: pyforge.steward.gate.summary_checks
  provider: openfeature-file
  default: {production: pr, staging: pr, dev: pr}
  scope: global
  fallback: "each workflow reports its jobs as before"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md"]
surface: [".github/workflows/cfe-regression-net.yml", ".github/workflows/pages.yml", ".github/workflows/pyforge-pip-install.yml", ".github/workflows/pyforge-station-tests.yml", ".github/workflows/marshal-local-recipes-seed-oracle.yml", ".github/workflows/platform-ci.yml", ".github/workflows/detectors.yml", "docs/governance/rulesets/required-checks.json", "src/shared/packages/pyforge-steward/**", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "scripts/protected_refs_ruleset_check.py", "scripts/_protected_refs_ruleset_lib.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# each path-filtered workflow reports one summary check

## Description

Each of the six path-filtered pull-request workflows reports one summary check on every pull request. The operator then adds those checks to the live ruleset.

A required check that never reports blocks every merge, so this is high risk.

## Requirements

- **STEWRD-CAP-218 — summary:** WHEN a pull request opens or updates, each path-filtered workflow shall report its summary check.
- **STEWRD-CAP-218 — untouched:** WHEN a pull request touches none of a workflow's paths, that workflow's summary check shall pass.
- **STEWRD-CAP-218 — no work:** WHEN a pull request touches none of a workflow's paths, that workflow shall run none of its suite jobs.
- **STEWRD-CAP-218 — failure:** IF a suite job of a workflow fails or is cancelled, THEN that workflow's summary check shall fail.
- **STEWRD-CAP-218 — ruleset:** The tracked required-checks ruleset shall list each summary check beside `detectors` and `lint-types`.
- **STEWRD-CAP-218 — selection:** `pr-preflight` shall select the same lanes for a diff as it did before the summary checks existed.
- **STEWRD-CAP-218 — flagged off:** WHEN a suite job is skipped by its gate flag, the summary check shall treat that job as skipped.
- **STEWRD-CAP-218 — listed:** WHEN a suite job is skipped by its gate flag, the summary check shall name that job.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 summary | any pull request | each of the six summary checks is reported | meta-test of the six workflows |
| STEWRD-CAP-218 untouched | a pull request outside a workflow's paths | its summary check passes | unit test of the summary step |
| STEWRD-CAP-218 no work | a pull request outside a workflow's paths | no suite job runs | meta-test of the workflow's job conditions |
| STEWRD-CAP-218 failure | a failed or cancelled suite job | the summary check fails | unit test of the summary step |
| STEWRD-CAP-218 ruleset | the tracked ruleset | it lists every summary check | meta-test |
| STEWRD-CAP-218 selection | fixture diffs | the same lanes as before | unit test of lane selection |
| STEWRD-CAP-218 flagged off | a suite job skipped by its flag | the summary check passes | unit test of the summary step |
| STEWRD-CAP-218 listed | a suite job skipped by its flag | the summary names that job | unit test of the summary step |
| STEWRD-CAP-218 flag states | `pyforge.steward.gate.summary_checks` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_summary_checks_flag.py` |

Verify:

- STEWRD-CAP-218 summary: given any pull request, each of the six summary checks is reported (meta-test of the six workflows).
- STEWRD-CAP-218 untouched: given a pull request outside a workflow's paths, its summary check passes (unit test of the summary step).
- STEWRD-CAP-218 no work: given a pull request outside a workflow's paths, no suite job runs (meta-test of the workflow's job conditions).
- STEWRD-CAP-218 failure: given a failed or cancelled suite job, the summary check fails (unit test of the summary step).
- STEWRD-CAP-218 ruleset: given the tracked ruleset, it lists every summary check (meta-test).
- STEWRD-CAP-218 selection: given fixture diffs, the same lanes as before (unit test of lane selection).
- STEWRD-CAP-218 flagged off: given a suite job skipped by its flag, the summary check passes (unit test of the summary step).
- STEWRD-CAP-218 listed: given a suite job skipped by its flag, the summary names that job (unit test of the summary step).
- STEWRD-CAP-218 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_summary_checks_flag.py` runs `pyforge.steward.gate.summary_checks` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-29 (gate flags)

## Notes

- Operator act: after the summary checks report on a pull request, the operator applies the updated ruleset on GitHub. The live rules on main then list each summary check. The ruleset check compares the live ruleset with the tracked document, so the operator's act and this change land together.
- The six workflows are cfe-regression-net, pages, pyforge-pip-install, pyforge-station-tests, marshal-local-recipes-seed-oracle and platform-ci.
- Beyond the criteria: before the operator applies the ruleset, read the summary checks of one pull request that touches no suite path.
- needs: doctor:96.*
