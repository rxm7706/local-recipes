---
id: 5
type: spike
title: "Can a picture on a slide carry a text alternative?"
parent: epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck
covers: [PPLWKB-CAP-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, docs/reference/library-llms-full.md]
after: [1]
refined: false
hitl: true
risk: low
flag-exempt: planning-ledger-only   # it writes a record of what was found, and no code of the product
---

# Can a picture on a slide carry a text alternative?

## Description

Before the slide deck is built, one sample file shows whether the slide library that the spine names can give a picture a text alternative that the office program finds.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test: it is a spike, and the written finding with its sample file is the measurement, so a no is an answer and not a failing test; the finding names the library and its version, and says whether a text alternative can be set on a picture and by which documented or undocumented means; a person opens the sample deck in its office program, runs the program's own accessibility checker and records what it says of the picture and of the slide titles; where the answer is no, the finding names what would give the text alternative instead, and the spine's `pyforge-pipeline-workbench:AD-68` is brought to match before the deck is built

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck/epic-pyforge-pipeline-workbench-take-a-run-away-as-a-workbook-or-a-deck.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E27: Take a run away as a workbook or a deck, line 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-68`
