---
id: 3
type: story
title: "Ticket trace fails a pull request once its count is zero"
parent: epic-doctor-s-converted-history-passes-v7-s-rules-and
covers: [DOCTOR-CAP-107, DOCTOR-REQ-40]
okrs: []
invariants: []
created: '2026-12-19'
story: 84-3-ticket-trace-fails-a-pull-request-once-its-count-is-zero
spec: spec-pyforge-doctor
difficulty: 'medium'
flag-exempt: detector-or-gate
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/ticket-trace-baseline.json", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py", "scripts/detectors.py", ".github/workflows/detectors.yml", "pixi.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py
  - scripts/detectors.py
  - .github/workflows/detectors.yml
  - docs/dreams/pyforge-steward.md
after: ['84.1', '84.2']
refined: true
hitl: false
risk: low
---

# Ticket trace fails a pull request once its count is zero

## Description

`ticket-trace` fails a pull request from the day it reports nothing, so a coverage gap cannot be merged unseen again. The source reports each gap as a FAIL, keeps no baseline, and runs as a blocking step and a row of `detectors-ci`.

## Requirements

- **DOCTOR-CAP-107 — Gap fails:** WHEN a ticket trace reports a gap of any class for an initiative, the `ticket-trace` source shall report one FAIL finding for that class.
- **DOCTOR-CAP-107 — Undeclared fails:** IF a trace declares a different count of ids than the ticket's requirement lines, THEN the source shall report a FAIL `ticket-trace-undeclared` finding.
- **DOCTOR-CAP-107 — Clean tree:** WHEN a tree has no gap of any class, the source shall report one OK row for each initiative.
- **DOCTOR-REQ-40 — Exit 2:** WHEN the source reports a FAIL finding, `python -m pyforge.doctor.sources ticket-trace --json` shall exit 2.
- **DOCTOR-REQ-40 — Exit 0:** WHEN the source reports no FAIL finding, `python -m pyforge.doctor.sources ticket-trace --json` shall exit 0.
- **DOCTOR-CAP-107 — Blocking option:** WHEN `--fail-unevaluable` is given and the script prints no JSON report, the source shall report a FAIL `ticket-trace-unavailable` finding.
- **DOCTOR-CAP-107 — Advisory without it:** WHILE `--fail-unevaluable` is absent, the source shall report a report that is not JSON as a WARN `ticket-trace-unavailable` finding.
- **DOCTOR-CAP-107 — No baseline read:** WHEN the Story is done, the `ticket-trace` source shall read no baseline, whatever the tree holds.
- **DOCTOR-CAP-107 — No baseline file:** WHEN the Story is done, doctor's package data shall hold no `ticket-trace-baseline.json`.
- **DOCTOR-REQ-40 — Blocking step:** WHEN a pull request runs the Detectors job, a blocking step shall run `ticket-trace` with `--fail-unevaluable` after the advisory sweep.
- **DOCTOR-REQ-40 — Detectors row:** WHEN `detectors-ci` runs, the `detectors-ci` task shall run `ticket-trace` as a row of it.
- **DOCTOR-CAP-107 — No new axis:** WHILE the Story is built, the build session shall add no `ticket-trace` source to `doctor check` or `monitor --fleet`.
- **DOCTOR-CAP-107 — Exit domain:** WHILE the Story is built, the build session shall leave Doctor's exit codes at 0, 2 and 130.
- **DOCTOR-CAP-107 — Line follows:** WHEN the Story is done, the capability line of DOCTOR-CAP-105 shall say that the source fails a pull request.
- **DOCTOR-CAP-107 — Suites pass:** WHEN the Story is done, each of `pyforge-doctor-test` and `pyforge-doctor-live-test` shall exit 0 in the `pyforge-doctor` environment.

## Invariants & Boundaries

- Must not change: an id, a requirement line other than those the Story names, an archive copy, a dated Dream entry, `doctor check`'s default set, `monitor --fleet`'s axes or Doctor's exit domain.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Gap fails | a fixture tree with one gap in each class | one FAIL finding per class, led by the initiative | `test_sources_ticket_trace.py`, shown red first |
| Undeclared fails | a trace that declares fewer ids than the ticket holds lines | a FAIL `ticket-trace-undeclared`, no OK row | `test_sources_ticket_trace.py`, shown red first |
| Clean tree | a fixture tree with no gap | one OK row for each initiative, exit 0 | `test_sources_ticket_trace.py`, live-tree case |
| Exit codes | `python -m pyforge.doctor.sources ticket-trace --json` on a fixture with one gap, then on a clean one | exit 2, then exit 0 | the dispatcher test |
| Not JSON | the script prints text with exit 0, with and without `--fail-unevaluable` | a FAIL with the option and exit 2; a WARN without it and exit 0 | the dispatcher test |
| No baseline | the package data and the source module | no `ticket-trace-baseline.json`, no `load_baseline` | the unit test and `git diff --stat` |
| Planted gap | a scratch copy of the tree with one planted gap | the blocking step's own command exits 2 | run the step's command on the copy |
| Wiring | `scripts/detectors.py`, `.github/workflows/detectors.yml`, `pixi.toml` | `ticket-trace` is a row of `detectors-ci` and a blocking step | the wiring unit test and a read of the three files |
| Suites pass | doctor's two suites | exit 0 | `pixi run -e pyforge-doctor pyforge-doctor-test` and `pyforge-doctor-live-test` |

Verify: `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py -q` exits 0 with the gating cases, each shown red first, and `python -m pyforge.doctor.sources ticket-trace --json` exits 0 on the merged tree once every rewrite Story is done.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md, section Description (HARD boundaries)
- initiative — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements (DOCTOR-CAP-107, DOCTOR-REQ-40)
- evidence — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md, Story 84.3
- rulings — docs/dreams/pyforge-steward.md, entries of 2026-12-07 ((am), (an), (au)) and 2026-12-18

## Notes

- needs: steward:166.1
- needs: steward:166.2
- needs: steward:166.3
- needs: steward:166.4
- needs: marshal:140.1
- needs: marshal:140.2
- needs: herald:75.1
- needs: herald:75.2
- needs: scribe:45.1
- needs: scribe:45.2
- needs: atlas:58.1
- needs: atlas:58.2
- needs: mason:52.1
- needs: mason:52.2
- needs: warden:39.1
- needs: warden:39.2
- Decision: 2026-12-19 — the lead's instruction for this lane: build the gate before the other stations' rewrite lanes have merged. The count on the integration branch is above zero until every rewrite Story is done and herald Story 74.6 has its plan, so the Story's own stop clause (a count above zero, or a rewrite Story not `done`, changes nothing) is read as holding the merge, not the build: the branch goes to `main` only after the eighteen rewrite Stories are `done` and the count reads zero. The plan carries the counts and the statuses read at build.
- Assumption: the check codes keep the names the advisory source gave them, one FAIL per class (`ticket-trace-<class>`), because the archived Story's `ticket-trace-gap` and `spec-lint-finding` name no check the source ever had; a rename would break the contract table, the fleet picture and the docs that cite them.
- Assumption: the blocking step's option is the one `hunk-survival` already has, `--fail-unevaluable`, which the archived Story calls the blocking step's option; a source that cannot read its input is a FAIL under it and a WARN without it.
