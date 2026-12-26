---
id: 10
type: story
title: "A week of the reference project's runs stands beside the project's own count"
parent: epic-django-kedro-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-8, E16-M1]
okrs: [OKR-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md]
after: [6, 7, 8, '174.23']
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A week of the reference project's runs stands beside the project's own count

## Description

The keeper of the reference project lets a week pass and reads the runs that the service holds beside the project's own count of them. The share of its runs that are on record then stands as a figure, whoever started them.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A test of the weekly check, given runs counted and runs on record, passes; before the week begins atlas has landed its two Stories, the reporting hook in the project's lock and settings, and the counter, a hook of atlas's own that adds one line to a file at the start of each run and uses nothing of the product (rulings 105 and 106); runs of the reference project from a terminal, from an agent's tool and from its weekly job all stand in one list, each marked as reported; when the week ends, the weekly check records which share of the runs that the project counted without the product's hook is on record, with both counts, the commit and the dates (the band of OKR-11 is proposed); the keeper records for each run of that week that failed or ran long whether the hook was the cause, and the count of runs that failed or ended more than 5 seconds (proposed) later because of it is 0; the diff of this Story changes no file of `pyforge-atlas`; the weekly check is a program in the product's folder, and it reads the project's own count as a file that it is given; the token of the reference project stands in no tracked file and in no recorded result; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-record-a-run-started-elsewhere/epic-django-kedro-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E16: Record a run started elsewhere, and section OKRs, OKR-11 with its counter-metric
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section Deferred decisions and risks, the row Who counts the runs for Runs on record
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, section The reference project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/test-design-django-kedro-2026-12-24/test-design-qa.md, scenario P1-002, and the row of OKR-11 under Measures
- ticket — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Boundaries, the touch point `pyforge-atlas`
- dream — docs/dreams/django-kedro.md, section Operator rulings, ruling 51

## Notes

- The hook in the lock and settings of `pyforge-atlas` is a change of atlas's own, in atlas's initiative; this Story reads its result and changes no line there. The service of the week is the one that 174.23 starts.
- Stories of other epics that this one names: 174.23, *The root step starts each part of the service under an account of its own*.
