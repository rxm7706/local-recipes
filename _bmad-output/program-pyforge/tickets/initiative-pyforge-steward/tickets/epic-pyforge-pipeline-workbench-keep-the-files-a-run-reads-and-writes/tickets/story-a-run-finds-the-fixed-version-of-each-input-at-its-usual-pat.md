---
id: 2
type: story
title: "A run finds the fixed version of each input at its usual path"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, DJKDRO-CAP-10, E19-L02, E19-L09, E19-L10]
invariants: [INV-3, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [1, '176.6', '176.15']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run finds the fixed version of each input at its usual path

## Description

A run finds each kept file at its path in the catalog in the version that was fixed for it, takes a file that the commit holds from the commit, and starts without a cache that has no version yet. A run that lacks a needed file is refused before it starts, and is told how to go on.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of `seed_gaps` with its three kinds of input together, and of the mark of an attached folder beside them, fail with the behaviour that they test taken out and pass with it (this Story's part of `P1-001`), because 174.19, 176.6 and 176.15 built each kind and the mark; when a run starts, each kept file stands at its path in the catalog with its modification time and the marker files beside it, and its digest inside the container equals the ledger's; a run of `seed_gaps` gets its seed files from the commit, and the run record names them under that commit and pins no version of them; a first run with a file that the owner marked as a cache starts without it and its record names the file as absent, and a later run gets the newest version that exists when it leaves the queue; a run that needs a kept file with no version is refused before anything runs, through the console and the API, and the refusal names the dataset, the reason and one next act (INV-30); `seed_gaps` reads its inputs with no changed line in the project's nodes or catalog; a dataset that a run reads from outside the store, the class *Outside* of `pyforge-pipeline-workbench:AD-21` and an attached folder, stands in the run record as unpinned; every sample of this Story that reads or writes a folder of the host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); on the disposable machine, `pixi run test-machine 178.2`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 2, 9 and 10
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-2, INV-3 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-21`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The reference project
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P1-001
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E19

## Notes

- INV-30 asks for one next act, and `pyforge-pipeline-workbench:AD-21` offers two. The entry follows the PRD (the epic's Notes, Source conflict).
- New against 174.19, *A run finds each input where its class puts it*, and 176.6, *A run that lacks something fixed is refused, with the way to fix it*: the three kinds of input proved together on `seed_gaps`, and the mark of an attached folder beside them.
- Stories of other epics that this one names: 176.15, *A project gets a folder of the host that its runs can only read*.
- Check beyond the criteria: a version imported while a run waits does not change what that run reads, because the fixed request names the version of each pinned input before the run queues (source: spine, `pyforge-pipeline-workbench:AD-15`).
