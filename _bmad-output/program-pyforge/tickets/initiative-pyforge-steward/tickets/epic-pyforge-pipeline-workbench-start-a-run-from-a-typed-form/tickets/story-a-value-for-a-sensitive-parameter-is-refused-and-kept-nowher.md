---
id: 7
type: story
title: "A value for a sensitive parameter is refused and kept nowhere"
parent: epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form
covers: [PPLWKB-CAP-14, PPLWKB-CAP-10, E03-L10]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [4, '182.9', '177.3']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A value for a sensitive parameter is refused and kept nowhere

## Description

A parameter that the project names as sensitive stands in the form by name, with no field. A request that sets it is refused, points to the project's secrets, and its value is stored nowhere.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the refused request and of the search for the value pass (this Story's part of `P0-029`); the project names its sensitive parameters in the client package's settings, and the hook and the check job read that one list; the form shows each by name with no field; a request that sets one, by the form or the API, is refused and points to the project's secrets (E03-L10); after that request a search of the database, the snapshot, the logs and the files of a built Kedro-Viz site finds the value nowhere; a canary value of such a parameter that the commit of a sample holds, made when the test runs, stands in neither the snapshot nor a file of the built Kedro-Viz site, which the runner blanks before it sends the site (`pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-52`), while the code archive may hold it; the snapshot gives the name without the value, and a receipt and its strip show the name and never a value; where the registry names a flag for requesting a run with parameter values, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form, line 10
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-14`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-15`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Key Screens, Fill in a typed form
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-029

## Notes

- Unknown: the architect says how a run gets the value of a sensitive parameter that an owner keeps among the secrets of the project
- The secrets that the refusal points to are built by Epic 184, later in the same release.
- A timer that sets such a parameter is 185.4.
