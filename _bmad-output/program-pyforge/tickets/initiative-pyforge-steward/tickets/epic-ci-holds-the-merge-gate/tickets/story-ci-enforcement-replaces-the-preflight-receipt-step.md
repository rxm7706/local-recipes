---
id: 3
type: story
title: "CI enforcement replaces the preflight receipt step"
parent: epic-ci-holds-the-merge-gate
covers: [STEWRD-CAP-218]
after: [2]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.steward.gate.detectors_sweep
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the detector sweep runs on every pull request"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md"]
surface: [".github/workflows/detectors.yml", "scripts/preflight_receipt_check.py", "scripts/detectors.py", "src/shared/packages/pyforge-steward/**", "docs/governance/machine-readiness.yaml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "tests/scripts/**", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-doctor/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# CI enforcement replaces the preflight receipt step

## Description

The Detectors job fails on a red detector sweep and no longer waits for a preflight receipt. The receipt stays as optional evidence.

This changes what can reach main, so this is high risk.

## Requirements

- **STEWRD-CAP-218 — sweep:** IF the repo-scope detector sweep does not exit 0, THEN the Detectors job shall fail.
- **STEWRD-CAP-218 — receipt:** The Detectors job shall pass a pull request whose head carries no preflight receipt.
- **STEWRD-CAP-218 — parity:** Every lane of the full `pr-preflight` shall have a blocking counterpart in CI.
- **STEWRD-CAP-218 — evidence:** A green full `pr-preflight` shall still post the `pyforge/preflight-full` status.
- **STEWRD-CAP-218 — kept:** The Detectors job shall keep each blocking step it held before this Story, except the receipt step.
- **STEWRD-CAP-218 — skipped:** WHEN a detector's switch is `off`, the detector runner shall list that detector as skipped.
- **STEWRD-CAP-218 — sweep flag:** WHEN the sweep's gate switch is `off`, the Detectors job shall record the skipped sweep and pass.
- **STEWRD-CAP-218 — trigger:** The Detectors workflow shall run on `pull_request` and leave post-merge work to a `push` trigger on `main`.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-218 sweep | a planted detector failure | the Detectors job fails | meta-test of the sweep step |
| STEWRD-CAP-218 receipt | a green pull request with no receipt | the Detectors job passes | meta-test that the receipt step is gone |
| STEWRD-CAP-218 parity | the full preflight lane list | each lane maps to a blocking CI job or step | meta-test |
| STEWRD-CAP-218 evidence | a green full run | the status is posted | unit test |
| STEWRD-CAP-218 kept | the Detectors workflow | every earlier blocking step but the receipt step remains | meta-test |
| STEWRD-CAP-218 skipped | a detector whose switch is off | the output lists it as skipped | unit test |
| STEWRD-CAP-218 sweep flag | the sweep switch off | the Detectors job records the skip and passes | unit test of the sweep step |
| STEWRD-CAP-218 trigger | the Detectors workflow | it runs on pull_request | meta-test |
| STEWRD-CAP-218 flag states | `pyforge.steward.gate.detectors_sweep` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_flag.py` |

Verify:

- STEWRD-CAP-218 sweep: given a planted detector failure, the Detectors job fails (meta-test of the sweep step).
- STEWRD-CAP-218 receipt: given a green pull request with no receipt, the Detectors job passes (meta-test that the receipt step is gone).
- STEWRD-CAP-218 parity: given the full preflight lane list, each lane maps to a blocking CI job or step (meta-test).
- STEWRD-CAP-218 evidence: given a green full run, the status is posted (unit test).
- STEWRD-CAP-218 kept: given the Detectors workflow, every earlier blocking step but the receipt step remains (meta-test).
- STEWRD-CAP-218 skipped: given a detector whose switch is off, the output lists it as skipped (unit test).
- STEWRD-CAP-218 sweep flag: given the sweep switch off, the Detectors job records the skip and passes (unit test of the sweep step).
- STEWRD-CAP-218 trigger: given the Detectors workflow, it runs on pull_request (meta-test).
- STEWRD-CAP-218 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_detectors_sweep_flag.py` runs `pyforge.steward.gate.detectors_sweep` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-ci-holds-the-merge-gate/epic-ci-holds-the-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- This Story follows 241.1 and 241.2, so the receipt step goes only once CI enforces what the receipt stood for.
- Beyond the criteria: the pull request that carries this Story is itself merged on green CI with no receipt.
- The session-denial row on posting the receipt stays until the operator applies the hook patch of Epic 244.
- Further gate keys this Story declares once doctor Story 96.2 allows several keys: one pyforge.<owner>.gate.<name> key for each detector the sweep newly enforces.
- needs: doctor:96.4
