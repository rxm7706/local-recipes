---
id: 13
type: story
title: "A person makes, lists and ends API tokens that reach no further than their own rights"
parent: epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in
covers: [DJKDRO-CAP-3, DJKDRO-CAP-11, E22-L14]
invariants: [INV-7, INV-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [6, 8, 12, '174.30']
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person makes, lists and ends API tokens that reach no further than their own rights

## Description

A person makes an API token on their own page, sees it once, lists their tokens and ends one. A token does no more than its holder may and lasts a year at most.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of making, listing and ending a person's token, and of what a token may do pass (this Story's part of `P1-029`); on Your page a person makes a token, which is shown once under the words 'Copy it now. PyForge Pipeline Workbench cannot show it again', and the database holds its hash and not the token; the list gives each token's name, what it may do and the day it expires, with 'End it' (E22-L14); a token that asks for more than its holder's grants allow is refused, and so are an expired one and an ended one (INV-7); no token is made that expires later than one year after it is made; a call with a token meets the same permission check and leaves the same audit record as the same act in the console (INV-8); making a token and ending one each leave an audit event; the walk through the registry covers the new operations, and calls with each scope of a token; making a token answers `capability_off` while the flag `api-tokens` is off, and a token can still be listed and ended then (ruling 82); after a recovery by the command of 175.12 the account's API tokens still work, and each can still be ended on its own (ruling 88); the scan of Your page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the eleventh wrong, ended or expired token of a person within one minute from one address is refused by the limit of 175.5 (PRD `E22` line 10); a second person, whom the suite makes, is shown none of the first person's tokens and can end none of them, through every way in (PRD `E22` line 14); `pixi run test 175.13`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in/epic-pyforge-pipeline-workbench-bring-the-service-up-and-sign-in.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22: Bring the service up and sign in, line 14
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-7 and INV-8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-44`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0 row P0-017 and P1 row P1-029
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections People and Agents, Tokens, and Information Architecture, the row Your page
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 47

## Notes

- Unknown: the operator looks at the page of Story 177.5, the first real page of `E16`, before this page is built (rulings 47 and 91)
- No sketch of Your page exists; the design has its epic draw it (EXPERIENCE.md, Information Architecture). Until then the text of EXPERIENCE.md holds.
- Check beyond the criteria: no token of any scope can import a file (source: `pyforge-pipeline-workbench:AD-64`; test design, `P0-017`).
