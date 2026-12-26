---
id: 2
type: story
title: "The service takes a run's reports and marks each fact as reported"
parent: epic-django-kedro-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-8, DJKDRO-CAP-10, E16-L02]
invariants: [INV-24, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [1, '174.7']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The service takes a run's reports and marks each fact as reported

## Description

A program that holds a project's reporting token can send a run's events, and the service keeps them as one run record with each fact marked as observed or reported. A report that the service cannot take is refused with its reason and one next act.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the receiving act, of the marks that the service sets and of each refused report, driven by a scripted sender, pass (this Story's part of `P0-004`, `P0-029` and `P1-029`); a scripted sender reports a run's start, node states, datasets and end, and the service derives the run's state from them, each move with its mover, reason and time (`django-kedro:AD-17`, `django-kedro:AD-27`); what the sender said reads `reported`, what the service itself saw, such as when a report arrived and with whose token, reads `observed`, and a report has no field that sets a mark (`django-kedro:AD-18`); a reported commit stays `reported`, because nothing fetches it yet; a report of a success that did not happen reads as reported in the record and in the API's answer (INV-24); a sensitive parameter that a report names without a value is kept by its name alone; a report with no token, with a token of another project, with an ended or an expired token, or with a field that the contract does not know is refused; reports past the limit of 100,000 events for one run, or of 50 a second for one token (proposed), are refused; each refusal carries a code, its reason and one next act (INV-30); the end event of a run of one process closes its record, the record's digest is stored and added to the audit chain, and what arrives later changes nothing in it (`django-kedro:AD-27`, `django-kedro:AD-50`); `run-event.schema.json` and the part of `run-record.schema.json` for a reported run stand as contract files, with the events of each run numbered; where the registry names a flag for the act of reporting, a call of it answers `capability_off` while that flag is off; the end of a run that several processes report is as the open question on it was answered; every sample of this Story that fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-record-a-run-started-elsewhere/epic-django-kedro-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, sections Invariants (INV-24 and INV-30) and E16: Record a run started elsewhere
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, `django-kedro:AD-17`, `django-kedro:AD-18`, `django-kedro:AD-27`, `django-kedro:AD-47`, `django-kedro:AD-50` and `django-kedro:AD-60`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, sections Contract index and What must be proved first
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenarios P0-004, P0-029 and P1-029

## Notes

- Unknown: the architect says when a reported run of several processes ends, and in which state if they disagree
- Writes `run-event.schema.json` and the part of `run-record.schema.json` for a reported run.
- Check beyond the criteria: the tests of the module `record` on reported runs also pass with `engine` left out (source: `django-kedro:AD-3`).
