---
id: 4
type: story
title: "A dashboard opens for a signed-in person with a grant, at an address of its own"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [DJKDRO-CAP-29, DJKDRO-CAP-11, E25-L02]
invariants: [INV-7, INV-17, INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, .claude/docs/kedro-ecosystem-knowledge-base.md]
after: [3]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A dashboard opens for a signed-in person with a grant, at an address of its own

## Description

A person with a grant on a project opens its dashboard already signed in, at an address that shares nothing with the console, and nobody else can open it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a person with and without a grant and of a page that tries to read the console's cookie pass; a person with a grant opens the dashboard and is not asked to sign in again; a person without a grant and an anonymous caller are refused by every way in (INV-7); the dashboard is served on the host name for viewers; no cookie of the console reaches it and none that it sets reaches the console (E25-L02); a sample dashboard page that tries to read the console's cookie or to call the console as the person gets nothing; the ticket is made for one person and one dashboard, lasts and is renewed as `pyforge-pipeline-workbench:AD-52` says, and a ticket of another person or project is refused; the policy of each response lets the page load from that host alone, so that the page loads nothing from a host that nobody listed (INV-17, `pyforge-pipeline-workbench:AD-52`); the policy does not stop the page from sending what it shows elsewhere, and the install guide says so; before the dashboard opens, the console says that the page comes from the project and is not one of its own for accessibility (INV-19); dashboards of two projects keep apart as the answer to the open question on their origin says, and a sample of two projects records what a page of one can read or change of the other's in the browser, which the install guide says; an install with one host name does as the answer to the open question on it says; opening a dashboard leaves an audit event; every sample of this Story that serves a hostile dashboard page or opens one on a network that blocks and logs every other host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, line 2 and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7, INV-17 and INV-19
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-44`, `pyforge-pipeline-workbench:AD-52`, `pyforge-pipeline-workbench:AD-70`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Pages the project controls* and *Dashboards, there and back*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states dashboards and explore

## Notes

- Unknown: the architect says whether the dashboards of two projects may share one origin in the browser; the architect says what a live dashboard does on an install with one host name only; the designer draws the pages of this Story (the Notes of Epic 198)
