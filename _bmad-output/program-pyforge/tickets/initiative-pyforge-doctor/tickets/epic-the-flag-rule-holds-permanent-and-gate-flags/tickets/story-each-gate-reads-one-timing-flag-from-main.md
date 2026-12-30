---
id: 4
type: story
title: "each gate reads one on-or-off switch from main"
parent: epic-the-flag-rule-holds-permanent-and-gate-flags
covers: [DOCTOR-CAP-124]
after: [2, 3]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.doctor.gate_flag_reader
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "every gate runs as before"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md"]
surface: ["src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-marshal/**", "scripts/**", "tests/scripts/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# each gate reads one on-or-off switch from main

## Description

A gate registry maps each gate to one binary on/off switch, and one reader returns that switch from main. GitHub workflow triggers decide when work runs.

Every later gate depends on this reader, so this is high risk.

## Requirements

- **DOCTOR-CAP-124 — registry:** The gate registry shall map each gate to one key of the form `pyforge.<owner>.gate.<name>`.
- **DOCTOR-CAP-124 — guild:** The gate registry shall map a cross-station gate to a `pyforge.guild.gate.<name>` key.
- **DOCTOR-CAP-124 — binary:** A gate switch shall hold one of `on` or `off`.
- **DOCTOR-CAP-124 — main:** The gate reader shall read gate switches from `origin/main`.
- **DOCTOR-CAP-124 — base:** WHEN the gate reader runs in CI on a pull request, it shall read gate switches from that pull request's base.
- **DOCTOR-CAP-124 — missing:** IF a gate switch is missing or unreadable, THEN the gate reader shall read it as on.
- **DOCTOR-CAP-124 — skip:** WHEN a gate switch is `off`, the gate shall skip, record the skip and exit 0.
- **DOCTOR-CAP-124 — protected:** The gate registry shall mark each gate of the protected set.
- **DOCTOR-CAP-124 — trigger:** The gate reader shall leave the choice of `pull_request`, `push` to `main` or `schedule` to the workflow trigger.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: wiring every existing gate, which steward Epic 245 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 registry | the gate registry | each row names one well-formed key | meta-test |
| DOCTOR-CAP-124 guild | the flag gate's row | a pyforge.guild.gate key | meta-test |
| DOCTOR-CAP-124 binary | a gate switch with another value | validation fails | unit test |
| DOCTOR-CAP-124 main | a branch that turns a gate off while main has it on | the reader returns on | unit test |
| DOCTOR-CAP-124 base | a CI pull-request checkout | the reader uses the base commit | unit test |
| DOCTOR-CAP-124 missing | a missing key | the reader returns on | unit test |
| DOCTOR-CAP-124 skip | a gate whose switch is off | a recorded skip and exit 0 | unit test |
| DOCTOR-CAP-124 protected | the gate registry | each protected gate is marked | meta-test |
| DOCTOR-CAP-124 trigger | a workflow with a schedule trigger | the reader does not treat schedule as a flag value | unit test |
| DOCTOR-CAP-124 flag states | `pyforge.doctor.gate_flag_reader` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader_flag.py` |

Verify:

- DOCTOR-CAP-124 registry: given the gate registry, each row names one well-formed key (meta-test).
- DOCTOR-CAP-124 guild: given the flag gate's row, a pyforge.guild.gate key (meta-test).
- DOCTOR-CAP-124 binary: given a gate switch with another value, validation fails (unit test).
- DOCTOR-CAP-124 main: given a branch that turns a gate off while main has it on, the reader returns on (unit test).
- DOCTOR-CAP-124 base: given a CI pull-request checkout, the reader uses the base commit (unit test).
- DOCTOR-CAP-124 missing: given a missing key, the reader returns on (unit test).
- DOCTOR-CAP-124 skip: given a gate whose switch is off, a recorded skip and exit 0 (unit test).
- DOCTOR-CAP-124 protected: given the gate registry, each protected gate is marked (meta-test).
- DOCTOR-CAP-124 trigger: given a workflow with a schedule trigger, the reader does not treat schedule as a flag value (unit test).
- DOCTOR-CAP-124 flag states: `src/shared/packages/pyforge-doctor/tests/unit/test_gate_flag_reader_flag.py` runs `pyforge.doctor.gate_flag_reader` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-doctor.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- The protected set is flag_gate_check, ledger-regression, writer-lock, record_loss_check, the secret scans, lint-types, the station suites, marshal's verification, failed-review and red-CI gates, and the core session denials.
- Enforcement of the protected set, by the session hook and by marshal holding the pull request, lands in the later steward and marshal epics.
- Beyond the criteria: a fixture test of a gate forces that gate on, so switching it off on main leaves its own tests green.
- Decision: 2026-12-30 — the five-state timing flag is replaced by a binary on/off switch. Workflow triggers decide when work runs.
