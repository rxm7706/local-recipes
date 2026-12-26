---
id: 4
type: story
title: "A team keeps a glossary of its terms and how they relate"
parent: epic-pyforge-pipeline-workbench-say-what-the-data-means
covers: [DJKDRO-CAP-35, DJKDRO-CAP-10, DJKDRO-CAP-11]
invariants: [INV-19, INV-28, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [3]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A team keeps a glossary of its terms and how they relate

## Description

An install has one glossary of the team's terms. A term has a description, relates to other terms by a verb from a closed list, and can be named on a column.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a term, of a relation with a verb of the list and with one outside it, and of a proposed term pass; a person adds a term and its description to the glossary at `/glossary/`, names it on a column, and relates it to another term with a verb of the closed list (`pyforge-pipeline-workbench:AD-38`); a verb outside the list is refused with the reason and one next act (INV-30); a term or a relation that an agent proposed is shown as a proposal until a person accepts it (INV-28); a replaced description of a term keeps the former one with its author and its dates; where the registry names a flag for the glossary, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-say-what-the-data-means/epic-pyforge-pipeline-workbench-say-what-the-data-means.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, *Delivers*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row on verbs between terms
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Information Architecture and Exports, Lineage and Meaning

## Notes

- Unknown: the architect says which verbs relate two terms; the product manager says who may read and who may write the one glossary of an install, when a term says something about a project
