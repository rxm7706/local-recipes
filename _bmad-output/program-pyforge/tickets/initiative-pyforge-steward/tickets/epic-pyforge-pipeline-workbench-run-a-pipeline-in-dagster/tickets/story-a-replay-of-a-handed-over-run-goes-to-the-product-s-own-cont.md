---
id: 6
type: story
title: "A replay of a handed-over run goes to the product's own container and says so"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [DJKDRO-CAP-32, E23-L03]
invariants: [INV-24, INV-25]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A replay of a handed-over run goes to the product's own container and says so

## Description

A person replays a run that Dagster executed. The product runs the replay in a container of its own and says that the original did not run there.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of such a replay pass. A replay of a run that executed in Dagster starts in the product's own container, through the checks of any replay, while the project is still set to Dagster; no replay is handed to Dagster; the replay says that the original did not run there (E23-L03), on its page and in the API's answer; it loads the pinned versions of the original's fixed request; what it can compare with the original is as the answer to the open question says, and the page names each output that it cannot compare; where the registry names a flag for a replay, that call answers `capability_off` while the flag is off; the scan and the keyboard walk of the page pass; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`

## Notes

- Unknown: the architect says what a replay of such a run compares, since a handed-over run saves nothing to the store
- Needs the replay of `E07`, which the wait on Story 192.11 holds.
