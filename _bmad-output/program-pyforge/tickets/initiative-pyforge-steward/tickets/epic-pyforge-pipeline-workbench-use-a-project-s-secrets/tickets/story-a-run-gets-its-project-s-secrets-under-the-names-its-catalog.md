---
id: 3
type: story
title: "A run gets its project's secrets under the names its catalog uses"
parent: epic-pyforge-pipeline-workbench-use-a-project-s-secrets
covers: [DJKDRO-CAP-15, E20-L02, E20-L03, E20-L07]
invariants: [INV-4, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, '182.9']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run gets its project's secrets under the names its catalog uses

## Description

A run of a project gets that project's secrets as Kedro credentials, with no file in its checkout. No run of another project and no job that only reads, builds or draws gets one.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a catalog entry that needs a secret, of another project that asks for it and of the jobs that get none pass (this Story's part of `P0-008`); a catalog entry that needs a secret loads in a run under the name that the catalog uses, with no change to the project (E20-L03); a run of another project that asks for the secret by name gets an empty entry (E20-L02, hostile case `secret-other`); a `fetch` job gets the credential that fetches the code and no other secret of the project, a `build`, `check` or `view` job gets none (`pyforge-pipeline-workbench:AD-12`), and a sample that puts its secrets into its own pipeline description publishes none (E20-L07, `secret-in-jobs`); the secret enters on standard input, is never written to a file, and stands in no image, command line or container setting; from release Watch on the supervisor opens a secret only for a job whose code came from the address it was saved for; every sample of this Story that reads the host or a neighbouring job runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E20: Use a project's secrets, lines 2, 3 and 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-11`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-12`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section QA Infrastructure Setup, the hostile cases `secret-other` and `secret-in-jobs`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-008

## Notes

- Unknown: the architect says how a run gets the value of a sensitive parameter that an owner keeps among the secrets of the project
