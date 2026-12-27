---
id: 21
type: story
title: "The reference project's pipelines run here, and the equal ones are counted"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-5, E01-M3]
okrs: [OKR-10]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [12, 13, 15, 19]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The reference project's pipelines run here, and the equal ones are counted

## Description

Every pipeline of the reference project runs on the host and here against the same recorded answers, and the number of those that write the same outputs stands on record. Each pipeline that does not count has its reason beside it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that the harness takes all twelve pipelines, at each release, and gives each a count or a reason passes; each pipeline runs on the host, which is the machine that the session runs on, and in the product, installed on the disposable machine of 174.32 and reached as the folder's `README.md` says, against the same recorded answers of its outside sources; a pipeline counts when its outputs here equal those of the host by digest, or else by rows; no line of the project's nodes and catalog was changed for it; the count stands on record beside the bands of OKR-10 (proposed), with the reason for each pipeline that does not count; each dataset that a run read or wrote outside the store, the class *Outside* of `pyforge-pipeline-workbench:AD-21` and an attached folder, is marked as unpinned in its record (INV-3); `pixi run test 176.21`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, OKR-10, and section Invariants, INV-3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-13` and `pyforge-pipeline-workbench:AD-21`, and section The reference project
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-001`, and section NFR Test Coverage Plan, the measure of OKR-10

## Notes

- The reference project keeps DuckDB 2.0.1 with Ibis 12.0.0, as its floors and the lock have them, and nothing changes for the trials (ruling 104).
