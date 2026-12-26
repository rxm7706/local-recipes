---
id: 10
type: story
title: "At the reference load the pages and the log stay in their bands"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [DJKDRO-CAP-23, PROVE-R02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# At the reference load the pages and the log stay in their bands

## Description

Release Prove is the first that an outside team may be offered, so its load test runs at the PRD's reference load on the reference machine.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of the load driver, which fails a run whose figure is outside its band, passes (this Story's part of `P1-004` and `P1-005`); on the reference machine, with the load from a second machine: 100 projects and 10,000 stored runs seeded, 50 people watching, 20 runs at once that are each limited to 512 MB, and 4 saves at once (ruling 35; test design, *Measures*); a project, run or dataset page is usable within the Passable band of OKR-7, and a written line reaches a watching browser within the Passable band of OKR-8, each at the 95th percentile (both proposed) (PROVE-R02); no line is missed after a reconnect (gate `QG-012`); the figures stand on record with the commit and the lock digest of the release; the reference machine is a virtual machine that is marked disposable, and the load never runs on the workstation; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the reference machine and the reference load, and the rows OKR-7 and OKR-8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-24`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 35
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Measures, and Exit Criteria, gate QG-012

## Notes

- Unknown: the architect says which run caps for a person, a project and the install let the reference load start (`pyforge-pipeline-workbench:AD-22`; test design, blocker 4); steward and the operator say who runs the second machine
