---
id: 3
type: story
title: "An agent proposes a description or a term, and it is a proposal until a person accepts it"
parent: epic-pyforge-pipeline-workbench-say-what-the-data-means
covers: [DJKDRO-CAP-35, DJKDRO-CAP-10, DJKDRO-CAP-11, E30-L04]
invariants: [INV-19, INV-28, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '194.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# An agent proposes a description or a term, and it is a proposal until a person accepts it

## Description

An agent that acts for a person proposes a text or a term through the agent door. It stands as a proposal, with who made it, for whom and from what, until a person accepts, changes or refuses it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a proposal, of accept, of edit then accept and of refuse pass; through the agent door an agent proposes a description of a dataset or of a column, and a term; an agent can only propose, and it is refused to accept, by the agent door and by the API with its own credential; each proposal shows which agent made it, for whom, and from what it was made (E30-L04); before a person accepts it, the page shows it as a proposal that is not accepted, and it stands in no export and on no page as fact (INV-28); a person accepts it, edits and then accepts it, or refuses it; an accepted text stands with both names, on the page and in the audit record; a refused text is not proposed again; where the registry names a flag for a proposal, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-say-what-the-data-means/epic-pyforge-pipeline-workbench-say-what-the-data-means.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E30: Say what the data means, line 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-28
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-38`, `pyforge-pipeline-workbench:AD-48`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents, *Suggestions*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state meaning

## Notes

- Unknown: the architect says how an agent states what a proposal was made from, whether the service checks it, and when two refused texts count as the same
