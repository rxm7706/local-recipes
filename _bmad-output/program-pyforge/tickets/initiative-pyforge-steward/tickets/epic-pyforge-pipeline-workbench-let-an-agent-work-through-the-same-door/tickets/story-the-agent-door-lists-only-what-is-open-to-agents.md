---
id: 2
type: story
title: "The agent door lists only what is open to agents"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [DJKDRO-CAP-25, DJKDRO-CAP-10, E10-L01, E10-L06, E10-R01]
invariants: [INV-7, INV-8, INV-20, INV-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The agent door lists only what is open to agents

## Description

An agent reaches the product through the agent door, which speaks the Model Context Protocol. It lists projects and their pipelines, and says nothing about a project that its owner has not opened to agents.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests with the protocol's own test client, and the walk through the registry with the agent door as a way in, pass (this Story's part of `P0-017` and `P0-027`); the door follows the Model Context Protocol revision 2026-07-28, which the protocol's own test client confirms (E10-L01); each tool of the door is a registered operation with the same permission check and audit event as every other way in (INV-8, `pyforge-pipeline-workbench:AD-48`); an agent lists the projects and lists a project's pipelines (E10-R01); it gets nothing about a project that its owner has not opened to agents (E10-L06), and nothing about one on which its person holds no grant, each as for a thing that does not exist; an owner opens a project to agents, on a page and through the API, nobody else can, and the act leaves one audit event; an install ships the agent door turned off, as every plug-in; an administrator turns it on by command, and while it is off each tool answers `capability_off` (INV-20); with the door stopped, a call that needs it is refused and nothing else of the service changes (INV-26); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, lines 1 and 6
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-8, INV-20 and INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-48`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 24 and 31

## Notes

- Unknown: the architect says which library serves this revision of the protocol and its tasks extension, and by which transport and address the door answers; the designer says on which page an owner opens a project to agents; the product manager says whether an owner can close it again, and what then becomes of the runs that agents have asked for
- In the recommended order it is the first part that a team chooses, so the parts page comes with this epic (PRD `E17`; ruling 28; 194.8).
