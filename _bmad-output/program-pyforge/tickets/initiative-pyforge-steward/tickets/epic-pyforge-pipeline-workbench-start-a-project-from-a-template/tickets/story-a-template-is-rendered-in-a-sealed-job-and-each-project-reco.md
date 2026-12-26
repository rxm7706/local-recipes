---
id: 3
type: story
title: "A template is rendered in a sealed job, and each project records it"
parent: epic-pyforge-pipeline-workbench-start-a-project-from-a-template
covers: [PPLWKB-CAP-38, E12-L03, E12-L04]
invariants: [INV-1, INV-4, INV-5, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, docs/reference/library-llms-full.md]
after: [2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A template is rendered in a sealed job, and each project records it

## Description

The product renders a project from a template in a job sealed as a run is, so that code in a template can harm nothing. It writes into the project which template it came from, and at which version.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the job that renders a template pass on a real Podman. Such a job has the sealed shape of a run: no root, no Linux capability, no network device but loopback, a read-only root and its limits (`pyforge-pipeline-workbench:AD-9`), and it holds no credential of the service or of a project (E12-L03, INV-4); no process of the service loads the template's code (INV-1); a hostile template that reads the service's secrets, reaches for a host, reads outside its workspace, forks, fills its disk or ignores a stop fails at each, and these samples runs on the virtual machine, marked disposable, and never on the workstation; the template is fetched from a listed host only (INV-17); the rendered project holds the template and its version, and a test reads them from the project (E12-L04); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-project-from-a-template/epic-pyforge-pipeline-workbench-start-a-project-from-a-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template, lines 3 and 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-6`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-10`
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4 and INV-5

## Notes

- Unknown: the architect says which tool renders a template (the PRD names `copier` and `cruft` as candidates) and how code of a template is held inside the job
