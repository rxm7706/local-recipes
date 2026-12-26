---
id: 2
type: story
title: "An install makes its own secrets and answers on its own machine only"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-2, E22-L04, E22-L08]
invariants: [INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['174.2', '174.5']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An install makes its own secrets and answers on its own machine only

## Description

Each install creates its own secrets on the machine and refuses to start while one of them still holds a published example value. Until a certificate or a trusted proxy is configured, the service answers on the machine's loopback address only.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a start with an example value or a missing secret and of an answer over TLS with a certificate pass (this Story's part of `P1-013` and `P0-013`); every secret of the service is created on the machine at install, and two installs share no secret value (E22-L04); no file of a release holds a secret that an install uses; a start with any example value that the documents list is refused, and so is a start with a secret that is missing, with the reason and one next act (INV-11); with no certificate and no trusted proxy configured, the service answers on the loopback address, and a request from the other of the two hosts of ruling 48 gets no answer (E22-L08); with a certificate that the test makes when it runs, that request is answered over TLS, and no private key stands in the tree; `pixi run test 175.2`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, lines 4 and 8
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-59`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Consistency conventions, the row Settings
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0 row P0-013 and P1 row P1-013
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 48

## Notes

- It takes over what makes the secrets, which the root step of 174.2 began, and the installer of 175.9 calls it.
- The call from outside goes from one of the two hosts of ruling 48 to the other.
- Stories of other epics that this one names: 174.2, *The root step makes six accounts, and each opens only what its row allows*.
- Check beyond the criteria: with a certificate and without one, the service serves no plain HTTP on an address that is not loopback (source: `pyforge-pipeline-workbench:AD-54`).
