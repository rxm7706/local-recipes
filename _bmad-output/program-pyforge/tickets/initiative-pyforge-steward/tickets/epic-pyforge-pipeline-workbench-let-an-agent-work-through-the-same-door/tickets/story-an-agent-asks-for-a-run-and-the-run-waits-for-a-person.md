---
id: 4
type: story
title: "An agent asks for a run, and the run waits for a person"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [PPLWKB-CAP-25, PPLWKB-CAP-24, E10-L02, E10-L05, E10-L09, E09-L02.2, E10-R01]
invariants: [INV-8, INV-10, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2, '193.3', '193.5']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An agent asks for a run, and the run waits for a person

## Description

A run that an agent asks for waits for a person's approval, unless the project owner has turned that off for the pipeline. The record names the agent and its person.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a request by each way in, with the hold on and off, pass (this Story's part of `P2-010` and `P1-016`); an agent asks for a run with one changed value through the agent door, and with its own credential at the API, and each time the run is `waiting` and its record names the agent beside the person (E10-L02, E10-L05); only an owner of the project turns the hold off, on a page and through the API, nobody else can, and the change leaves one audit event; once an owner has turned it off for one pipeline, an agent's run of it starts with no approval, unless the project itself asks for approval; the agent cannot approve, and the person for whom it acts cannot approve either unless the owner has allowed it (INV-10, E09-L02.2); a run that is asked at the API with the person's own API token counts as the person's and is not held by this line, and the guide of the release says so (E10-L09); a run that is asked through the agent door is held, as line 2 says, whatever credential the door is shown (E10-L02); the approver's page says that an agent asks, for whom and by which way in, and shows the agent's own explanation, if it gives one, as a quotation marked 'In its own words, not checked'; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E10: Let an agent work through the same door, lines 2, 5 and 9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Journeys, Ana's agent asks
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-43`, `pyforge-pipeline-workbench:AD-48`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section People and Agents
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state approve
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P2-010

## Notes

- Unknown: the designer says on which page an owner turns the hold off for a pipeline
