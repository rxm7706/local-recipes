---
id: 1
type: story
title: "The estate's identity provider is proved to give offline access"
parent: epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need
covers: [PPLWKB-CAP-19, REPEAT-R04]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: ['187.1']
refined: false
hitl: true
risk: high
flag-exempt: planning-ledger-only
---

# The estate's identity provider is proved to give offline access

## Description

Before sign-in through a provider is built on it, a person shows that the estate's identity provider issues a refresh token and that a person's groups can be read again with no session.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test, because it is a person's act against an outside service that no test lane reaches, and it changes no code. It runs on the host that steward names and never on the workstation, and it does not start until a host with a route to the provider is named, since the disposable machine of the test design has none: a refresh token is issued and the person's groups are read again with no session; a dated record says pass or fail and names no person, no machine, no address and no credential; if it fails, the service refuses a timer or a token of a provider's user, as `pyforge-pipeline-workbench:AD-43` says, and the PRD, the spine and each Story that rests on offline access are brought to match before they are built

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need/epic-pyforge-pipeline-workbench-give-each-person-the-access-they-need.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, *Decisions someone must take*, the row Refresh tokens
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-43`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Open questions, the row on offline access
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, *Other proofs that come before a stage*, offline access

## Notes

- Unknown: steward says whether the estate's identity provider gives this service offline access; steward says which host runs the proof, since the disposable machine of the test design has no route to a real network
