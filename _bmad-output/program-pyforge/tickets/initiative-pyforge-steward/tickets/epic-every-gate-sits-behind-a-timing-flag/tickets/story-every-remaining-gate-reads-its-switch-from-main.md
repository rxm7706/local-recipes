---
id: 1
type: story
title: "every remaining gate reads its switch from main"
parent: epic-every-gate-sits-behind-a-timing-flag
covers: [STEWRD-CAP-222]
after: ["241.3"]
refined: false
hitl: false
risk: high
flag:
  key: pyforge.steward.gate_flags
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "each gate runs as it does on this Story's start"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-gate-sits-behind-a-timing-flag/epic-every-gate-sits-behind-a-timing-flag.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md", "docs/reference/story-spec-flag-block.md", "scripts/gate_flags.toml"]
surface: ["src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-mason/**", ".github/workflows/**", "scripts/**", "tests/scripts/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/platform/tests/test_openfeature_file_flags.py", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "pixi.toml", ".pre-commit-config.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/github-workflows.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md"]
---

# every remaining gate reads its switch from main

## Description

The operator turns one gate off on main, and CI, preflight, marshal, pytest and that gate's hook skip the gate. A branch that edits a switch does not change the gates that judge it.

This Story also puts the remaining keys, overlays and registry rows in place, because a skip cannot be proved until each gate has one switch. Every remaining gate depends on this wiring, so this is high risk.

## Requirements

- **STEWRD-CAP-222 — registry:** The gate registry shall map each remaining live gate to one key of the form `pyforge.<owner>.gate.<name>` or `pyforge.guild.gate.<name>`.
- **STEWRD-CAP-222 — keys:** The flag tree shall hold `pyforge.herald.gate.roadmap`, `pyforge.mason.gate.cfe_seam`, `pyforge.scribe.gate.bmad_estate`, `pyforge.scribe.gate.instruction_parity`, `pyforge.scribe.gate.team_memory`, `pyforge.steward.gate.summary_checks`, `pyforge.steward.gate.detectors_sweep`, `pyforge.steward.gate.pre_push` and `pyforge.steward.gate_flags`.
- **STEWRD-CAP-222 — overlays:** Each environment overlay shall hold `pyforge.steward.gate.detectors_sweep` and `pyforge.steward.gate.pre_push`.
- **STEWRD-CAP-222 — binary:** Each gate switch shall hold one of `on` or `off`.
- **STEWRD-CAP-222 — trigger:** GitHub workflow triggers `pull_request`, `push` to `main` and `schedule` shall decide when work runs.
- **STEWRD-CAP-222 — main:** CI, local preflight, marshal, pytest and each gate's hook shall read that gate's switch from `origin/main`.
- **STEWRD-CAP-222 — base:** WHEN a gate runs in CI on a pull request, it shall read that gate's switch from the pull request's base.
- **STEWRD-CAP-222 — skip:** WHEN a gate's switch is `off` on main, CI, preflight, marshal, pytest and its hook shall skip it, record that skip and exit 0.
- **STEWRD-CAP-222 — list:** WHEN a run skips one or more gates, that run shall list each skipped gate.
- **STEWRD-CAP-222 — branch:** IF a branch edits a gate switch, THEN the gates that judge that branch shall keep the switch values from `origin/main`.
- **STEWRD-CAP-222 — parked:** The parked-loop checks `story-status`, `loop_stall_check`, `index_freshness_check`, `missing_preserve_check` and `bmad_loop_baseline_drift_check` shall stay in the tree with their switches `off`.
- **STEWRD-CAP-222 — pause:** The `PAUSE_*` repository variables shall stay the temporary pause.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: removing gates, which Epic 246 carries.
- Not in this Story: refusing an agent's change to a protected gate switch, which Story 245.2 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| STEWRD-CAP-222 registry | the gate registry | each remaining live gate has one well-formed key | meta-test |
| STEWRD-CAP-222 keys | the flag tree | the named keys are present | meta-test |
| STEWRD-CAP-222 overlays | `dev`, `staging` and `production` overlays | `pyforge.steward.gate.detectors_sweep` and `pyforge.steward.gate.pre_push` are present | meta-test |
| STEWRD-CAP-222 binary | a gate switch with another value | validation fails | unit test |
| STEWRD-CAP-222 trigger | a workflow with a `schedule` trigger | the reader does not treat `schedule` as a switch value | unit test |
| STEWRD-CAP-222 main | a branch that turns a gate off while main has it on | CI, preflight, marshal, pytest and the hook still run that gate | unit test |
| STEWRD-CAP-222 base | a CI pull-request checkout | the gate reads the base commit | unit test |
| STEWRD-CAP-222 skip | one gate's switch off on main | that gate skips, records the skip and exits 0 in CI, preflight, marshal, pytest and its hook | unit test |
| STEWRD-CAP-222 list | a run that skipped two gates | the run lists both skipped gates | unit test |
| STEWRD-CAP-222 branch | a branch that edits a gate switch | the judging gates keep main's values | unit test |
| STEWRD-CAP-222 parked | the five parked-loop checks | each stays in the tree and its switch is off | meta-test |
| STEWRD-CAP-222 pause | a `PAUSE_*` variable set | the matching workflow job stays paused | meta-test |
| STEWRD-CAP-222 flag states | `pyforge.steward.gate_flags` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` |

Verify:

- STEWRD-CAP-222 registry: given the gate registry, each remaining live gate has one well-formed key (meta-test).
- STEWRD-CAP-222 keys: given the flag tree, the named keys are present (meta-test).
- STEWRD-CAP-222 overlays: given the `dev`, `staging` and `production` overlays, `pyforge.steward.gate.detectors_sweep` and `pyforge.steward.gate.pre_push` are present (meta-test).
- STEWRD-CAP-222 binary: given a gate switch with another value, validation fails (unit test).
- STEWRD-CAP-222 trigger: given a workflow with a `schedule` trigger, the reader does not treat `schedule` as a switch value (unit test).
- STEWRD-CAP-222 main: given a branch that turns a gate off while main has it on, CI, preflight, marshal, pytest and the hook still run that gate (unit test).
- STEWRD-CAP-222 base: given a CI pull-request checkout, the gate reads the base commit (unit test).
- STEWRD-CAP-222 skip: given one gate's switch off on main, that gate skips, records the skip and exits 0 in CI, preflight, marshal, pytest and its hook (unit test).
- STEWRD-CAP-222 list: given a run that skipped two gates, the run lists both skipped gates (unit test).
- STEWRD-CAP-222 branch: given a branch that edits a gate switch, the judging gates keep main's values (unit test).
- STEWRD-CAP-222 parked: given the five parked-loop checks, each stays in the tree and its switch is off (meta-test).
- STEWRD-CAP-222 pause: given a `PAUSE_*` variable set, the matching workflow job stays paused (meta-test).
- STEWRD-CAP-222 flag states: `src/shared/packages/pyforge-steward/tests/unit/test_gate_flags_flag.py` runs `pyforge.steward.gate_flags` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-gate-sits-behind-a-timing-flag/epic-every-gate-sits-behind-a-timing-flag.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-222
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)
- reader — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/tickets/story-each-gate-reads-one-timing-flag-from-main.md, Requirements

## Notes

- needs: doctor:96.4
- Beyond the criteria: a fixture test of a gate forces that gate on, so switching it off on main leaves its own tests green.
- Decision: 2027-01-01 — remaining registry rows, flag-tree keys, overlays and the epic flag fold into this Story, because a setup-only Story cannot prove the skip.
