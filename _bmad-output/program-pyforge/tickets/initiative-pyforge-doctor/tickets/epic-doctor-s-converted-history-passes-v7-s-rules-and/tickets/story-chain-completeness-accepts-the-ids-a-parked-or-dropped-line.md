---
id: 7
type: story
title: "Chain-completeness accepts the ids a Parked or Dropped line names"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [DOCTOR-CAP-108]
okrs: []
invariants: []
created: '2026-12-19'
story: 84-7-chain-completeness-accepts-the-ids-a-parked-or-dropped-line
spec: spec-pyforge-doctor
difficulty: 'low'
flag-exempt: detector-or-gate
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py", "scripts/detectors.py", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/pixi-tasks.md", "docs/reference/judgement-vocabulary.md", "pixi.toml", "tests/scripts/test_detectors_doctor_sources.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_scope.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - docs/dreams/pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py
after: []
refined: true
hitl: false
risk: low
---

# Chain-completeness accepts the ids a Parked or Dropped line names

## Description

`chain-completeness` (INV-A) reports a capability line of an initiative's ticket as uncovered even when that ticket's Notes names the id on a `Parked:` or `Dropped:` line. `tickets.py trace` and the `ticket-trace` source accept those lines, so the two sources disagree on the same tree; this Story makes INV-A read them the way `tickets.py` reads them. It is the one source change the operator's parked and dropped rulings wait on before `chain-completeness` can leave the advisory set. No id is parked or dropped by this Story.

## Requirements

- **DOCTOR-CAP-108 — Parked id is not uncovered:** WHEN an initiative's ticket Notes names a capability line's id on a `Parked:` or `Dropped:` line, the `chain-completeness` source shall not report it as uncovered.
- **DOCTOR-CAP-108 — Own initiative only:** IF a `Parked:` or `Dropped:` line on another initiative's ticket names the id, THEN the `chain-completeness` source shall still report the line as uncovered.
- **DOCTOR-CAP-108 — Parser reuse:** The `chain-completeness` source shall read those lines through `tickets.py`'s own `_parked_ids`, loaded from Doctor's checkout copy of the script.
- **DOCTOR-CAP-108 — No second parser:** The `chain-completeness` source shall keep no parser of those lines of its own.
- **DOCTOR-CAP-108 — Other judgments unchanged:** The `chain-completeness` source shall keep every other INV-A to INV-D judgment as it is.

Verify: `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py -q` exits 0 with the Parked and Dropped cases, each shown red first: a capability line named on its own initiative's Notes is no FAIL, and a line named on another initiative's Notes is still a FAIL; `python -m pyforge.doctor.sources chain-completeness --json` reports no FAIL on the live tree, with the count before and after in the Story's evidence.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
- Dream — docs/dreams/pyforge-doctor.md, entry of 2026-12-19

## Notes

- Operator rulings (dt), (du), (ea) and (dy) of 2026-12-18 and 2026-12-19 name the ids on the Notes lines; the source reads them and never sets them.
- Ruling (ci): the source leaves the advisory set when its FAIL count reads zero; the docs that say "advisory until Epic 84" change in the same Story.
