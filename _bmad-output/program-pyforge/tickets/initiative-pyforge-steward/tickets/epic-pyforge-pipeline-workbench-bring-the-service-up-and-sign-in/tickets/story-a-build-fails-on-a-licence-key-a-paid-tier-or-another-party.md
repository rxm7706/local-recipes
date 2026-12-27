---
id: 14
type: story
title: "A build fails on a licence key, a paid tier or another party's mark"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [PPLWKB-CAP-12]
invariants: [INV-18, INV-21, INV-23]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [9]
refined: true
hitl: true
risk: low
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A build fails on a licence key, a paid tier or another party's mark

## Description

On every merge a search over the product's source and its release archive fails the build on a licence key, a paid tier or another party's mark. The product ships every feature in one open-source edition under Apache-2.0.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a planted licence key, a planted paid tier and a planted mark pass (this Story's part of `P2-007`); on every merge a search runs over `src/domains/pyforge-pipeline-workbench/` and over the release archive, and a planted licence key, a planted paid tier and a planted mark of another party each fail the build (INV-18, INV-21); no licence key, account tier or paid tier stands in the source or the documentation, and the licence in the folder and in the archive is Apache-2.0; for each release a person signs a short review that no feature is held back, which no search can show (INV-18, ruling 100); it is a record in `evidence/<commit>/reviews/` on which `pixi run check-record`, the command of 174.33, exits 0, and the build of a release is shown failing while that record is missing or does not pass; that of release Run looks at the commit of its gates (178.14) and is committed after it, so the build that asks for it reads the record from a later commit, where nothing of the product's folder outside its `evidence/` has changed, and builds what the commit of the gates holds (proposed); the written name review of INV-21 is due before release Run publishes anything (ruling 111), and 178.16 asks for it; the script that INV-23 asks, which runs before each push from the operator's machine, as a pre-push hook, with its list in a private file outside the repository (rulings 73 and 108), fails on its planted case where it runs, and neither the script, its list nor that case stands in this repository (`P0-028`, INV-23); the review that a person signs for a release also says that each large addition since the first commit was read, and the build of a release fails without that line (INV-23, ruling 100); the release archive holds a list of each part that it brings, the packages of its locks, PostgreSQL and what its images hold among them, with the part's name, version, licence and the text of that licence; the folder's file of accepted licences holds two lists, one for the libraries that the product's code imports (permissive licences, LGPL and MPL) and one for separate programs (any open-source licence), and names each licence; a planted part without a licence, a planted licence that the list of its kind does not name and a planted imported library under a licence that only a separate program may carry each fail the build; `pixi run test 175.14`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-18, INV-21 and INV-23
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-028 and P2-007, and Invariant coverage map
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 57 and 73

## Notes

- Unknown: The operator signs the short review that no feature is held back.
- New against 174.1, *The product's folder builds, installs and tests its own packages*, which only puts the licence file in place: the search over the source and the archive, on every merge, with a planted case.
- The operator has said which licences the archive may bring (PRD, decision *Licences of what the archive brings*): for libraries that the product's code imports, permissive licences, LGPL or MPL; for separate programs, any open-source licence; all of them listed.
