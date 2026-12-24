---
id: 1
type: story
title: "the ledger checks see a Story whose status sits in a result file"
parent: epic-doctor-reads-a-story-s-status-from-its-result-file
covers: [DOCTOR-CAP-115, DOCTOR-REQ-44]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: detector-or-gate   # the reader that the ledger detectors and the home-path check judge from
---

# the ledger checks see a Story whose status sits in a result file

## Description

The reader of plan statuses in git history, which `ledger-regression`, `ledger-direction` and marshal's durability check run, reads `story-<slug>-result.md` as it reads `story-<slug>-plan.md`. The `done-plan` exemption of `home-path-citations` goes by a done result file too.

## Requirements

Verify: a test that builds a store with a result-only Story fails while the reader returns no row for it and passes after; `ledger-regression` reports a result file whose `done` reads otherwise at HEAD; a test on the live tree finds each result-only Story returned; `home-path-citations` exempts a done result file as it exempts a done plan

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/epic-doctor-reads-a-story-s-status-from-its-result-file.md
