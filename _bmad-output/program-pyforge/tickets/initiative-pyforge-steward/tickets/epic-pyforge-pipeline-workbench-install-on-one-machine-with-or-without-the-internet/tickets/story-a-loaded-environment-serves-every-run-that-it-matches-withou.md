---
id: 5
type: story
title: "A loaded environment serves every run that it matches, without the internet"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [DJKDRO-CAP-23, E06-L03]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3, 4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A loaded environment serves every run that it matches, without the internet

## Description

An administrator loads a packed environment on an install, and each run whose package lock it matches uses it. A project packed on one machine then runs on one that has no internet.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of loading a packed environment and of a run that uses it pass (this Story's part of `P1-028`); an administrator loads a packed environment, and each run whose package lock it matches uses it, with no build and no connection outside (E06-L03); a project's run, from a file that another install packed, ends as `succeeded` on a machine without internet; a run whose environment differs in any part of the key, the project excepted, is not served by it (`pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-61`); the run's record names the image that it ran on; a person who is no administrator is refused, and loading leaves one audit event; where the registry names a flag for loading an environment, that call answers `capability_off` while the flag is off; the sample without internet runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-61`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-028

## Notes

- Unknown: the architect says what the service checks of a packed file before it loads it, since it holds the code that every matching run then executes
