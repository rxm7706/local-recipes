---
id: 1
type: spike
title: "Do Kedro's and Vizro's own agent tools start beside the agent door?"
parent: epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show
covers: [DJKDRO-CAP-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, .claude/docs/kedro-ecosystem-knowledge-base.md, docs/reference/library-llms-full.md]
after: ['195.1']
refined: false
hitl: false
risk: low
flag-exempt: planning-ledger-only   # it writes a record of what was found, and no code of the product
---

# Do Kedro's and Vizro's own agent tools start beside the agent door?

## Description

Before any settings name them, the agent tools of Kedro and Vizro are installed and started with the newest releases that resolve together.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it is a spike, and the written finding is the measurement, so a tool that does not start is an answer and not a failing test; the finding says, for `kedro-mcp`, `kedro-skills` and `vizro-mcp`, with each version and the version of the protocol library beside it, whether it installs and starts, and with which agent client; it says what each tool gives an agent, and that none of them starts a run or reads a result; it sets the result beside what was found on 2026-12-24, when the newest `kedro-mcp` did not import beside the newest `fastmcp`; every sample of this Story that installs packages from an index or starts an agent tool runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show/epic-pyforge-pipeline-workbench-let-one-agent-write-run-and-show.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E26: Let one agent write, run and show, *Known before the start*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-48`
- knowledge base — .claude/docs/kedro-ecosystem-knowledge-base.md
- catalog — docs/reference/library-llms-full.md

## Notes

- Unknown: the product manager says what ships if one of the agent tools does not start
