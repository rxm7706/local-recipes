---
id: 5
type: story
title: "One named catalogue holds the run, beside the list of the fields it dropped"
parent: epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources
covers: [DJKDRO-CAP-28, DJKDRO-CAP-10, E29-L04]
invariants: [INV-12, INV-17, INV-20, INV-26, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, docs/reference/library-llms-full.md]
after: [4]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# One named catalogue holds the run, beside the list of the fields it dropped

## Description

An administrator lists a catalogue's host and turns the sender on, and a finished run stands in that catalogue with the same inputs and outputs, beside a published list of what the catalogue did not keep.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the sender against a sample instance of the named catalogue and of an unlisted host pass; the sender stands behind its own flag and sends only to a host that an administrator has listed; to an unlisted host nothing is sent, and the person who asked is told why, with one next act (INV-17, INV-30); events leave only after the run has ended, at the catalogue's own address and in its batch form, and each carries the run's address (`pyforge-pipeline-workbench:AD-69`); in the sample instance the same run stands with the same inputs and outputs under names that match; the list of the fields that this catalogue dropped is found by reading back what it stored, and is published where the answer to the open question on it says; a catalogue that does not answer is named, no run changes its state for it, and no event goes anywhere else (INV-26); only the runs that the answer to the open question on it allows are sent, and no event names a project or a dataset that this answer does not allow, an input that a run read from another project included; the catalogue's token stands in no log, page or event (INV-12); where the registry names a flag for sending lineage to a catalogue, that call answers `capability_off` while the flag is off; every sample of this Story that runs a catalogue or reaches a host outside the product's own processes runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources/epic-pyforge-pipeline-workbench-walk-from-a-figure-back-to-its-sources.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E29: Walk from a figure back to its sources, *Delivers* and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-12, INV-17 and INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-37`, `pyforge-pipeline-workbench:AD-69`

## Notes

- Unknown: the product manager names the catalogue; the architect says where a catalogue's address and token are kept and who sets them; the operator says which projects' events go to a catalogue, who allows it, and whether an event may name an input of a project whose events do not go; the product manager says where the list of dropped fields is published; the designer draws the pages of this Story (the Notes of Epic 197)
