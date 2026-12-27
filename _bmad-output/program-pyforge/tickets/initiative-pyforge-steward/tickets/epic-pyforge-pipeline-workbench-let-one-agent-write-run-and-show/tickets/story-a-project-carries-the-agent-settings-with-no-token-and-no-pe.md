---
id: 2
type: story
title: "A project carries the agent settings, with no token and no person's address in them"
parent: epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show
covers: [PPLWKB-CAP-30, PPLWKB-CAP-10, E26-L01]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, .claude/docs/kedro-ecosystem-knowledge-base.md, docs/reference/library-llms-full.md]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project carries the agent settings, with no token and no person's address in them

## Description

A project owner gets into the project the settings that put Kedro's and Vizro's agent tools and skills beside the agent door, and nothing secret or personal comes with them.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the settings and of a scan of the project's files pass; the settings reach a project by the way that the answer to the open question on it names, and put Kedro's and Vizro's own agent tools and skills beside the agent door; they name only tools that the spike found to start; a scan of every file that the product wrote finds no token and no person's own address (E26-L01); the agent's credential is found where the answer to the open question on it says, and not in the project's files; an agent that uses these settings has the rights of its person and no more (INV-7); Kedro's and Vizro's tools hold no right in the product: none of them can start a run or read a result of the product (`pyforge-pipeline-workbench:AD-48`); every sample of this Story that starts one of Kedro's or Vizro's agent tools runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; where the registry names a flag for writing the agent settings, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E26: Let one agent write, run and show, line 1 and *Delivers*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-48`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents

## Notes

- Unknown: the architect says, with the product manager, how the settings get into a project; the architect says where an agent's credential lives when the project's settings hold no token; the designer says whether the agent settings have a place in the console
