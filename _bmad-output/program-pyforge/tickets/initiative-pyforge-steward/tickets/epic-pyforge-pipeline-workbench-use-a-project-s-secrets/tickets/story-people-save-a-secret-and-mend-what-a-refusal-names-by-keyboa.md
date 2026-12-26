---
id: 8
type: story
title: "People save a secret and mend what a refusal names, by keyboard and screen reader"
parent: epic-pyforge-pipeline-workbench-use-a-project-s-secrets
covers: [PPLWKB-CAP-11]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [6, 7]
refined: false
hitl: true
risk: low
flag-exempt: planning-ledger-only   # a person's act, which changes no code
---

# People save a secret and mend what a refusal names, by keyboard and screen reader

## Description

People walk the pages of this epic by keyboard and by screen reader, saving a secret and mending a refused save. The record says whether each step could be finished.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test and changes no code, because it is a person's act; a fault that it finds gets a Story of its own, with its test. Walks with NVDA in Firefox and with VoiceOver in Safari (proposed), and a keyboard walk, save a secret, read why a short one was refused and save it again, register a private repository and read which secret is missing, on every page of this epic; the scan finds nothing in either theme (INV-19); each walk leaves a signed record with its commit, date, pages and result, and none names a fault that is still open (gate `QG-006`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-006`
