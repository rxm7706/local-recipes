---
id: 6
type: story
title: "A silent run reads lost, and what it reports later stands beside that"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [DJKDRO-CAP-8, E16-L03.2, E16-L05, E16-L12]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [4, 5]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A silent run reads lost, and what it reports later stands beside that

## Description

A reported run that falls silent reads `lost` with the time it was last heard, and its page shows the gap in what it reported. What such a run reports later stands beside that state with its times, and changes nothing in it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the state `lost`, of the gap and of a late report pass (this Story's part of `P1-030`); a run whose process is killed reads `lost` after 3 minutes (proposed) with no report and no sign of life, counted while the service is up, and its page gives when it was last heard and does not say that it failed; the record of a `lost` run keeps when it was last heard and when it was declared lost, and its page gives both where the service was down meanwhile; a run that goes on while the service is stopped for longer than that is not `lost` when the service returns; with that rule in force, a run with a node that sleeps for 10 minutes stays `running` (PRD `E16` line 11); a Dagster job that holds no step for its end reads `lost`; a run whose reports are partly missing shows the gap on its page; with the connection cut for 5 minutes and the run then succeeding, the page says that it was lost and that it later reported success, with both times, the state stays `lost` (proposed) and the closed record is unchanged; the late report is kept beside the record with its time, a digest of its own and an audit event that names the digest of the closed record, and the API shows it too (`pyforge-pipeline-workbench:AD-27`, `pyforge-pipeline-workbench:AD-50`); the success that came late reads as reported (INV-24); the scan of each page, in both themes, finds nothing and the keyboard walk ends (INV-19); each page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes (INV-31); every sample of this Story that kills a process, a container or a machine runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; on the disposable machine, `pixi run test-machine 177.6`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, lines 3, 5 and 12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-27` and `pyforge-pipeline-workbench:AD-50`, and the section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenario P1-030
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 39

## Notes

- Two more states of the same page. The gap in the reports is shown here too.
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the one clock. Which Story builds which is the product owner's reading.
