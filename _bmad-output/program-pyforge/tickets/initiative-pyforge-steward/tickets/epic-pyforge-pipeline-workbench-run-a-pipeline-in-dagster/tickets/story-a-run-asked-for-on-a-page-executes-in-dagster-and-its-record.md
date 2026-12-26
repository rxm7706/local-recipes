---
id: 4
type: story
title: "A run asked for on a page executes in Dagster, and its record says what that gives up"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [PPLWKB-CAP-32, PPLWKB-CAP-10, PPLWKB-CAP-11, E23-R01, E23-R02]
invariants: [INV-8, INV-24, INV-25, INV-26, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, docs/reference/library-llms-full.md]
after: [2, 3, '193.3', '201.3']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run asked for on a page executes in Dagster, and its record says what that gives up

## Description

A project owner picks Dagster for a project. The product checks and fixes each request as before, hands the whole run to Dagster, and the run's page names each guarantee that Dagster does not give.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the executor protocol pass, one suite for the product's own container and for the Dagster part, against a real Dagster. An owner picks Dagster for a project, and anyone else is refused; a request for a run of that project is checked, fixed, sent for approval where the project asks for it and audited before it is handed over; the part hands Dagster the dispatch id, and one op calls the client's `run` command for the whole run (E23-R01); the run stands in the list of runs with the tag 'On Dagster' and links to its page in Dagster, and where a fact is Dagster's word the page says 'as Dagster reports'; the record names the part and each thing that it weakens, isolation, limits, environment, cancel and who holds the log, and the run page has one sentence for each (E23-R02, INV-25); a Dagster that does not answer, or a part that is off, refuses the request with the reason and one next act, and no run moves to another place (INV-26); a run of a pipeline that keeps no data is not handed over; the service loads no library of Dagster; where the registry names a flag for an act of the Dagster part, that call answers `capability_off` while the flag is off; the scan of each page, in both themes, finds nothing and the keyboard walk ends; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, Delivers and Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Extension points
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-24, INV-25 and INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Optional Parts
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 15

## Notes

- Unknown: the architect says who writes the Dagster job whose op calls the client's `run` command and how it reaches the team's Dagster; steward says which Dagster versions are supported and tested (spine, Explicitly deferred decisions, `E23`)
- Needs the approval of `E09` (Story 193.3), and the roles of `E05` and the seams of `E17`, which the wait on Story 192.11 holds.
