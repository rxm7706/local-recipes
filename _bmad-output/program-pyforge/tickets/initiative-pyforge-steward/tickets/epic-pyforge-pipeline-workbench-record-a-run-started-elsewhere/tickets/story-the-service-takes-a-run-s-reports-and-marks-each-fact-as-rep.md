---
id: 2
type: story
title: "The service takes a run's reports and marks each fact as reported"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-8, PPLWKB-CAP-10, E16-L02]
invariants: [INV-24, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, '174.7']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The service takes a run's reports and marks each fact as reported

## Description

A program that holds a project's reporting token can send a run's events, and the service keeps them as one run record with each fact marked as observed or reported. A report that the service cannot take is refused with its reason and one next act.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the receiving act, of the marks that the service sets and of each refused report, driven by a scripted sender, pass (this Story's part of `P0-004`, `P0-029` and `P1-029`); a scripted sender reports a run's start, node states, datasets and end, and the service derives the run's state from them, each move with its mover, reason and time (`pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-27`); what the sender said reads `reported`, what the service itself saw, such as when a report arrived and with whose token, reads `observed`, and a report has no field that sets a mark (`pyforge-pipeline-workbench:AD-18`); a reported commit stays `reported`, because nothing fetches it yet; a report of a success that did not happen reads as reported in the record and in the API's answer (INV-24); a sensitive parameter that a report names without a value is kept by its name alone; a report with no token, with a token of another project, with an ended or an expired token, or with a field that the contract does not know is refused; reports past the limit of 100,000 events for one run, or of 50 a second for one token (proposed), are refused; each refusal carries a code, its reason and one next act (INV-30); the end event of a run of one process closes its record, the record's digest is stored and added to the audit chain, and what arrives later changes nothing in it (`pyforge-pipeline-workbench:AD-27`, `pyforge-pipeline-workbench:AD-50`); a report whose names and values hold a NUL byte or the codes that colour or move a terminal is stored with each cleaned as `pyforge-pipeline-workbench:AD-23` says and comes back raw in no answer of the API, and a report that is no valid UTF-8 is refused; `run-event.schema.json` and the part of `run-record.schema.json` for a reported run stand as contract files, with the events of each run numbered; a report answers `capability_off` while the flag `reported-runs` is off (ruling 82); every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 177.2`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, sections Invariants (INV-24 and INV-30) and E16: Record a run started elsewhere
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-27`, `pyforge-pipeline-workbench:AD-47`, `pyforge-pipeline-workbench:AD-50` and `pyforge-pipeline-workbench:AD-60`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, sections Contract index and What must be proved first
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios P0-004, P0-029 and P1-029

## Notes

- Writes `run-event.schema.json` and the part of `run-record.schema.json` for a reported run.
- Check beyond the criteria: the tests of the module `record` on reported runs also pass with `engine` left out (source: `pyforge-pipeline-workbench:AD-3`).
