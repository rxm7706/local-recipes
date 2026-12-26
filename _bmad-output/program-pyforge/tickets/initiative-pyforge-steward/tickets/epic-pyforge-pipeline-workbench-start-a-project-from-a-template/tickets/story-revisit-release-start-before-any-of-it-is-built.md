---
id: 1
type: story
title: "Revisit release Start before any of it is built"
parent: epic-pyforge-pipeline-workbench-start-a-project-from-a-template
covers: [DJKDRO-CAP-38]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['192.11']
refined: false
hitl: true
risk: medium
flag-exempt: planning-ledger-only   # it changes tickets and planning documents, and no code
---

# Revisit release Start before any of it is built

## Description

Before anything of release Start is built, a person reads its epics and Stories against what the releases before it showed. Each Story is kept, written again or dropped.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test, because it is a person's reading of tickets; it changes tickets and planning documents, and no code. A dated record in the Notes of the release's two epics and in the initiative's memlog says whether what the PRD's Releases table says brings each epic in holds (a team without a Kedro project, for `E12`; ten projects made by `E12`, for `E14`, which cannot hold before `E12` has shipped); which figures and findings of the releases before it bear on the release; for each Story of the release whether it stands, was written again or was dropped, with the reason; and, for each open question that the Notes set for this revisit, the answer with who gave it and its date, or that it is open and which Story it holds. No other Story of the release is built before that record stands

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-project-from-a-template/epic-pyforge-pipeline-workbench-start-a-project-from-a-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table of the later releases
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E14: Keep projects current with their template
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the rows E12 and E14
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, Git hosts for pull requests

## Notes

- The store holds no wait on release Grow: this Story waits on Story 192.11, the close of release Prove, and the order of the later releases is the operator's.
