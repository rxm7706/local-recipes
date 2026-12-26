---
id: 1
type: story
title: "A release is one signed archive with a list of all it holds"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [PPLWKB-CAP-23, E06-L07, E06-L11]
invariants: [INV-18]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['191.1', '175.9']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A release is one signed archive with a list of all it holds

## Description

One command builds a release from one commit as one archive, with a software bill of materials and a signature of one release key. The key's fingerprint stands apart from the archive.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build of a release, of its package list and of its signature pass (this Story's part of `P1-028`); one command builds from one commit one archive that holds the packed service environment, the base image, the tool image, the sample project with its environment, the units, the installer, the client package and a package list (`pyforge-pipeline-workbench:AD-54`); the archive carries a software bill of materials, and a comparison with the images that it holds finds no package in the one and not in the other (E06-L07); the archive is signed with one release key that no install has, and the fingerprint that a reader checks it against is not taken from the archive (E06-L11); the tests sign with a key that they make when they run, and no private key stands in the tree; the release has the version that its tag `pyforge-pipeline-workbench-YYYY.M.D` carries (rulings 62 and 66), and the Story makes no tag and publishes nothing; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, lines 7 and 11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 62 and 66
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-028, and Exit Criteria, gate QG-012

## Notes

- Unknown: the operator says who holds the release key and where it is kept, where its fingerprint is published apart from the archive, and where the packages are published (ruling 62 leaves it open)
- Publishing a release or a fingerprint is the operator's act.
- 175.9, *One command installs the service, or names what the machine lacks*, installs from a first form of the archive.
