---
id: 3
type: story
title: "The form shows a field for each typed parameter of a pipeline"
parent: epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form
covers: [PPLWKB-CAP-14, E03-L01, E03-L02]
invariants: [INV-1]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/run-form.html]
after: [1, '174.15', '176.3']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The form shows a field for each typed parameter of a pipeline

## Description

A person sees one field for each parameter, built from the type hints of the pipeline's node functions, with the project's limits and description. A pipeline that gains a typed parameter shows a new field with no change to the product.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a field for each type and of an inferred type pass (this Story's part of `P0-024` and `P1-023`); for a sample with one parameter of each type the form shows a field of that type, with the limits and the description that the type carries (E03-L01); a parameter without a declared type has its type inferred from its default value, and the label of inferred stands on such a field and on no other (E03-L02); a nested type is a titled group; a commit that adds a typed parameter shows a new field, with no line of the product changed; the types are read by the check job in the project's own environment, and no process of the service loads Kedro for them (INV-1); `snapshot.schema.json` carries the types; the images of the typed form, in both themes, at the widths that the test design names, are compared with the accepted ones (`P3-002`); where the registry names a flag for reading a project for the form, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form, lines 1 and 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-14`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Key Screens, Fill in a typed form
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/run-form.html
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Contract index, the row on the snapshot and plan
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-024, P3-002
