---
id: 11
type: story
title: "Release Prove closes with every line checked and its gate passed"
parent: epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet
covers: [DJKDRO-CAP-23, PROVE-R01, PROVE-R02]
invariants: [INV-21]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [9, 10, '191.12', '191.13', '178.11']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Release Prove closes with every line checked and its gate passed

## Description

The coverage manifest names, for each numbered line of the two epics of release Prove, the test or the signed review that proves it, and each proof that the gate of the release asks has its record.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the manifest over the lines of release Prove, with a planted line without a marker, pass (this Story's part of `P1-025`); the coverage manifest of 178.11 takes the numbered lines of `E08` and `E06`, moved and held lines left out, and names a passing test or a signed review for each and for each invariant in scope (PROVE-R01, gate `QG-003`); each proof of gate `QG-012` has its record with the commit of the release: an untouched bundle verifies and an edited or otherwise signed one fails on another machine; the offline install reaches a finished sample run within the PRD's Passable band of OKR-1 with the network blocked; one changed byte stops the installer; the package list matches the images; the figures at the reference load; a project with a `uv.lock` runs (PROVE-R02); a written name review with commit, date and result stands before the first public package (INV-21); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet/epic-pyforge-pipeline-workbench-install-on-one-machine-with-or-without-the-internet.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-21
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, gates QG-003 and QG-012
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06

## Notes

- Unknown: the operator says whether a trademark search has cleared the name before the first public package (PRD, decision *Name*)
- 178.11, *Every numbered line of the release has a test or a signed review*, built the manifest for release Run.
- The load test of `QG-012` and the name review are no numbered lines of `E08` or `E06`.
