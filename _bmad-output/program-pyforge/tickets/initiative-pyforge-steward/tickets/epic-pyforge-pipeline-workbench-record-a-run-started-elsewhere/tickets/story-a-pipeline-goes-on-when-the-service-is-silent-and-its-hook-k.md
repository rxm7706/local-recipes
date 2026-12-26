---
id: 4
type: story
title: "A pipeline goes on when the service is silent, and its hook keeps reporting"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-8, E16-L03, E16-L11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A pipeline goes on when the service is silent, and its hook keeps reporting

## Description

A pipeline goes on to its own end when the service does not answer, and its hook holds up that end by a few seconds at most. While a run that reports itself goes on, the hook sends a sign of life, whatever the nodes do.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a pipeline whose service is silent and of the sign of life pass (this Story's part of `P1-002` and `P1-030`); with the service stopped in the middle of a run, or taking the connection and never answering, the pipeline ends with the same exit code as without the hook, at most 5 seconds (proposed) later; no node of that run waits for the service (`pyforge-pipeline-workbench:AD-27`); what the hook could not send by the end of its run is missing from the record, and a run that began and ended while the service was down leaves no record; when the service answers again before the run has ended, the reports that follow arrive; a sign of life arrives every 30 seconds (proposed) while the run goes on, and goes on arriving while a node sleeps for 10 minutes; `pixi run test 177.4`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, lines 3 and 11
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, Counter-metrics, the row of OKR-11
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-27`, and the section When a component is down
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios P1-002 and P1-030

## Notes

- Check beyond the criteria: with the database down, where the service answers 503, the run ends the same way (source: the spine, *When a component is down*).
- Of the six seams of `pyforge-pipeline-workbench:AD-72` (ruling 81) this Story needs the one clock. Which Story builds which is the product owner's reading.
