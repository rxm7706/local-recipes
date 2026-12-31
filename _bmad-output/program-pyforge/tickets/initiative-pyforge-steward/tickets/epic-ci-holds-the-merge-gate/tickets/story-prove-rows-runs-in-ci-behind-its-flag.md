---
id: 2
type: story
title: "prove-rows runs in CI behind its flag"
parent: epic-ci-holds-the-merge-gate
covers: [STEWRD-CAP-218]
after: [1]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.steward.gate.prove_rows
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "prove-rows runs on every pull request"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md"]
surface: [".github/workflows/detectors.yml", "src/shared/packages/pyforge-steward/**", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# prove-rows runs in CI behind its flag

## Description

CI proves each fixed deferred-work row a pull request resolves, behind one binary gate switch, and the local prove-rows lane stays.

A missing proof lets an unproven fix merge, so this is medium risk.

## Requirements

- **STEWRD-CAP-218 — prove:** WHEN a pull request resolves a fixed deferred-work row, CI shall run prove-rows on that row.
- **STEWRD-CAP-218 — whole:** Prove-rows shall prove a fixed row by reverting that row's whole fix in its own files.
- **STEWRD-CAP-218 — fail:** IF prove-rows fails on a pull request, THEN the Detectors job shall fail.
- **STEWRD-CAP-218 — none:** WHEN a pull request resolves no fixed deferred-work row, CI's prove-rows step shall pass.
- **STEWRD-CAP-218 — local:** The full `pr-preflight` shall keep the `preflight-prove-rows` lane.
- **STEWRD-CAP-218 — flag:** WHEN the prove-rows gate switch is `off`, CI and `pr-preflight` shall each skip prove-rows and record the skip.
- **STEWRD-CAP-218 — receipt:** WHEN prove-rows is skipped by its switch, a green full `pr-preflight` shall still record its receipt.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 prove | a branch that resolves a fixed row | CI runs prove-rows on it | meta-test of the Detectors workflow |
| STEWRD-CAP-218 whole | a fix spread over several hunks of one file | one proof reverts the whole fix | unit test |
| STEWRD-CAP-218 fail | a fixed row whose test passes without its fix | the Detectors job fails | unit test of the step |
| STEWRD-CAP-218 none | a branch with no resolved row | the step passes | unit test |
| STEWRD-CAP-218 local | the full preflight lane list | it holds preflight-prove-rows | meta-test |
| STEWRD-CAP-218 flag | the prove-rows switch off | both runners record a skip | unit test |
| STEWRD-CAP-218 receipt | a green full run with prove-rows switched off | the receipt is recorded | unit test |
| STEWRD-CAP-218 flag states | `pyforge.steward.gate.prove_rows` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_flag.py` |

Verify:

- STEWRD-CAP-218 prove: given a branch that resolves a fixed row, CI runs prove-rows on it (meta-test of the Detectors workflow).
- STEWRD-CAP-218 whole: given a fix spread over several hunks of one file, one proof reverts the whole fix (unit test).
- STEWRD-CAP-218 fail: given a fixed row whose test passes without its fix, the Detectors job fails (unit test of the step).
- STEWRD-CAP-218 none: given a branch with no resolved row, the step passes (unit test).
- STEWRD-CAP-218 local: given the full preflight lane list, it holds preflight-prove-rows (meta-test).
- STEWRD-CAP-218 flag: given the prove-rows switch off, both runners record a skip (unit test).
- STEWRD-CAP-218 receipt: given a green full run with prove-rows switched off, the receipt is recorded (unit test).
- STEWRD-CAP-218 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_prove_rows_flag.py` runs `pyforge.steward.gate.prove_rows` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Ruling D35 is amended: prove-rows blocks while its switch is on and proves the whole fix.
- needs: doctor:96.4
