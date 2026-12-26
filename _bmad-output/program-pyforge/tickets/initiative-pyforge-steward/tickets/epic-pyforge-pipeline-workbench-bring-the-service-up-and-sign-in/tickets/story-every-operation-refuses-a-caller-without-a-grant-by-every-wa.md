---
id: 8
type: story
title: "Every operation refuses a caller without a grant, by every way in"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [PPLWKB-CAP-3]
invariants: [INV-7, INV-8, INV-22]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, 7]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every operation refuses a caller without a grant, by every way in

## Description

One walk through every operation of the service shows that a caller without a grant is refused by every way in, and the build fails when an operation lacks its route in the API or a committed contract differs.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the walk over every operation, of a planted operation without a grant check or a route, and of a contract that differs from the registry pass (this Story's part of `P0-017` and `P1-018`); one walk through the registry calls each operation through each way in that it accepts, as an anonymous caller, as a signed-in person without a grant and as an administrator without a grant, and every operation on a project refuses all three, the same way for a project that does not exist and for one that is hidden (INV-7); an operation that needs no such grant, such as sign-in, stands on a list of exceptions that a person reviews, and an administrator may see that a project exists and what it is called; the same act by console, API and command line meets the same permission check and leaves the same audit record (INV-8); every operation of the console has a route in the API (INV-22); the build fails when `operations.json` or `openapi.json` differs from the registry; a planted operation without a grant check fails the walk, and a planted one without a route fails the build; the walk also sends each operation that changes something as a page of another site would, with a person's cookie and without the token of the console's form, with that token and another origin, and with neither, and each is refused before anything is written but the record of the refusal (`pyforge-pipeline-workbench:AD-43`); called as a command, a refused operation ends with exit code 1, a wrongly written call with 2 and a fault of the command itself with 70 (proposed, `pyforge-pipeline-workbench:AD-54`); a command writes UTF-8 under `LC_ALL=C` too, shown with a name outside ASCII, and prints a name that holds terminal codes escaped, and each page and each answer of the API names UTF-8 in its content type; `pixi run test 175.8`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7, INV-8 and INV-22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-47`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Contract index, the rows Operations and Public API
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-017 and P1-018

## Notes

- It takes over the contracts `operations.json` and `openapi.json` for `E22`: the build fails when one differs from the registry. The coverage manifest of gate `QG-003` is 178.11, *Every numbered line of the release has a test or a signed review*.
- Check beyond the criteria: Django's admin site is not installed, and no way in reaches a table past an operation (source: `pyforge-pipeline-workbench:AD-4`).
