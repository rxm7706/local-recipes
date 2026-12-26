---
id: 2
type: story
title: "Each private repository is fetched with a credential made for it alone"
parent: epic-pyforge-pipeline-workbench-use-a-project-s-secrets
covers: [PPLWKB-CAP-15, PPLWKB-CAP-10, E20-L01]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '176.1']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Each private repository is fetched with a credential made for it alone

## Description

A person registers a private repository with a key that the service makes for that project, or with a token. Removing one project's credential stops its fetch and nobody else's.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the two kinds of credential and of a removed one pass (this Story's part of `P0-030` and `P1-026`); for a private project the supervisor makes a deploy key pair and shows its public half for the owner to add at the git host, or the owner gives an HTTPS token; the repository registers only after a fetch with that credential has worked; with the credential of one project removed its fetch fails with the reason and one next act, and the other projects still fetch (E20-L01); only the `fetch` job gets the credential; the rules on schemes, listed hosts, SSH host keys and listed branches still hold, and the service has no identity of its own at a git host; every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); where the registry names a flag for saving a secret, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E20: Use a project's secrets, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-46`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-12`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state register
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-030, P1-026

## Notes

- A person adds the public key at the git host by hand.
