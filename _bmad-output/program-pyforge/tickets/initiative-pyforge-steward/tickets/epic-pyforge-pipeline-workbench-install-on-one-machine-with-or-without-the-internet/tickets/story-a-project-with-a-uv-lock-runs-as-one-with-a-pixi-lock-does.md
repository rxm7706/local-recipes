---
id: 6
type: story
title: "A project with a uv.lock runs as one with a pixi.lock does"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [PPLWKB-CAP-7, E06-R01]
invariants: [INV-2, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['191.1', '174.14', '176.6']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project with a uv.lock runs as one with a pixi.lock does

## Description

The service builds an environment from a `uv.lock` and runs the project on it, so that a team that uses that lock needs no other.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build from `uv.lock` and of its refused locks pass (this Story's part of `P1-014`); a commit with a `uv.lock` alone gets an image for which the build installed what the lock names and resolved nothing, and its run ends as `succeeded` (E06-R01); a package that the lock names only as source is refused by its name unless an owner allows it, since a `uv.lock` does not fix its build (`pyforge-pipeline-workbench:AD-13`); the environment's key holds the digest of the lock, and the run record names it; for such a commit the form and the receipt no longer ask for a `pixi.lock`; a commit with neither lock is refused with the reason and one next act (INV-30); every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, Supported versions
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-13`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 33
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row on `uv.lock`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-014
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06

## Notes

- Unknown: the product owner, with the product manager, says which epic reads `uv.lock`; the Story stands here until then, because ruling 33 wants it before release Prove ends
- No numbered line of the PRD holds `uv.lock`.
- 176.6, *A run that lacks something fixed is refused, with the way to fix it*, shows the command that makes a `pixi.lock`.
