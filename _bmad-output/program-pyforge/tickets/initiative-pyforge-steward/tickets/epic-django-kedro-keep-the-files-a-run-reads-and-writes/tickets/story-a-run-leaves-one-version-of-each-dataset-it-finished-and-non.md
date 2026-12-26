---
id: 1
type: story
title: "A run leaves one version of each dataset it finished, and none of the rest"
parent: epic-django-kedro-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, E19-L04, E19-L11]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md]
after: ['176.9', '176.10']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run leaves one version of each dataset it finished, and none of the rest

## Description

A run that succeeds leaves one version of each dataset that its nodes saved, an empty one included. A run that fails or is killed, stopped or cancelled leaves nothing from a node that had not finished, and says what it dropped.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of one ledger row for each version, of what a failed, a stopped and a cancelled run keep, of a gateway killed in the middle of a save and of the `backend` protocol pass (this Story's part of `P0-021` and `P0-001`); the cases of `P0-021` that 174.21 built stay green; a run that is killed while a node writes a file keeps no version from that node, and keeps the versions of the nodes that were heard as done; a failed, a stopped and a cancelled run keep the same and no more, and the run record names each version that was dropped; with the gateway killed in the middle of a save, no version holds a part of a file, and a run that still ends as `succeeded` holds every version; a run that succeeds holds a version of every dataset that its nodes saved, also where the project turns Kedro's own log messages down to `WARNING` or off, with the parts of a generator node in one version, on Kedro 1.9.0 and on the newest 1.x; a run that writes several datasets, one of them empty, adds one ledger row for each, which names that run, and no second row for any of them; the files stand behind the `backend` protocol, this Story writes the suite of that protocol, and the files pass it (`django-kedro:AD-35`); the path of a dataset, and two entries that share one, are read as the answer to the open question on them says; every sample of this Story that kills a process, a container or a machine runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-keep-the-files-a-run-reads-and-writes/epic-django-kedro-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 4 and 11
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Invariants, INV-13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Invariants and decisions, `django-kedro:AD-20`, `django-kedro:AD-31`, `django-kedro:AD-35`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section Capability map, the row E19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-001 and P0-021
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/django-kedro-handoff.md, section Run: E19

## Notes

- Unknown: the operator says, with the estimate for Run, above which size release Run is cut (ruling 36); the owner of Epic 178 says which fields of a catalog entry count as its path, and what happens with two entries that share one path
- New against 174.21: one row for each version, an empty dataset included, the versions of a stopped and of a cancelled run, and a gateway killed in the middle of a save.
- Stories of other epics that this one names: 174.21, *What a run writes is sent, and kept or dropped by its class*.
- Check beyond the criteria: while a version is pending, only the run that wrote it can read it (source: spine, `django-kedro:AD-31`).
