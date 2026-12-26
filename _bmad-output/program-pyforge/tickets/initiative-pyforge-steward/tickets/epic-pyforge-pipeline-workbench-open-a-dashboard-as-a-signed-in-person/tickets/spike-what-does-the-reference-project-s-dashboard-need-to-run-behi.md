---
id: 2
type: spike
title: "What does the reference project's dashboard need to run behind one socket?"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [DJKDRO-CAP-29]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, .claude/docs/kedro-ecosystem-knowledge-base.md, docs/reference/library-llms-full.md]
after: ['195.1']
refined: false
hitl: false
risk: medium
flag-exempt: planning-ledger-only   # it writes a record of what was found, and no code of the product
---

# What does the reference project's dashboard need to run behind one socket?

## Description

The reference project's own dashboard is run once in a container of its own, and the finding says what it needs before the run engine is built to give it that.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it is a spike, and the written finding is the measurement, so a part that does not work is an answer and not a failing test; the finding says, with the versions, whether the dashboard in the version that the project's lock holds serves one Unix socket under a path prefix; it lists what the dashboard's pages ask a browser to load from other hosts, and which of those pages stop working under the policy of `pyforge-pipeline-workbench:AD-52`; it says which datasets the dashboard reads and how, whether it needs the rights of its host's origin, how long it takes to start and how much memory it holds; it says whether the console's source line can stand on each of its pages without the service opening the files; where a finding breaks `pyforge-pipeline-workbench:AD-70`, the spine is brought to match before the next Story is built; every sample of this Story that runs the reference project's dashboard or its code runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, *Delivers*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-52`, `pyforge-pipeline-workbench:AD-70`
- knowledge base — .claude/docs/kedro-ecosystem-knowledge-base.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Pages the project controls* and *Dashboards, there and back*
