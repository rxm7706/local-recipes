---
id: 2
type: story
title: "An administrator lists a package, is told that it runs as trusted code, and only a listed package is loaded"
parent: epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote
covers: [DJKDRO-CAP-37, DJKDRO-CAP-10, DJKDRO-CAP-11, E32-L01, E32-L02]
invariants: [INV-19, INV-26, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '194.8']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# An administrator lists a package, is told that it runs as trusted code, and only a listed package is loaded

## Description

The service loads a part only from a package that an administrator has listed, and the console says at the listing that the part runs as trusted code inside the service.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of an installed and unlisted package, of a listed one and of the words on the listing page pass; a package that is installed and not listed is not loaded, and no code of it runs in any process of the service, which a marker that its import would write shows (E32-L01); once an administrator has listed it, and while its flag is on and its protocol version fits, its part is offered at its extension point; when an administrator lists a package, the console says that the part runs as trusted code inside the service (E32-L02), and the API and the command line say the same; a person who is not an administrator is refused to list or unlist; after a package is unlisted, the next act that needs its part is refused and names the part, and nothing takes its place (INV-26, INV-30); listing and unlisting each leave an audit event; where the registry names a flag for a part from outside, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E32: Add a part that someone else wrote, lines 1 and 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-55`, `pyforge-pipeline-workbench:AD-71`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts

## Notes

- Unknown: the product manager says how a package comes into the service's environment, which a release packs as one, and whether it stays there through an upgrade
