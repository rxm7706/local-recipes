---
id: 7
type: story
title: "An administrator replaces the signing key, and older bundles still check"
parent: epic-pyforge-pipeline-workbench-export-a-run-as-evidence
covers: [DJKDRO-CAP-22, E08-L12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [6]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator replaces the signing key, and older bundles still check

## Description

An administrator can replace the signing key and say whether the old one was retired or lost. The service keeps each former public key with the dates of its use and that reason.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a replaced key pass (this Story's part of `P0-009`); when an administrator replaces the key and names the reason, retired or lost (proposed), the service keeps the former public key with the dates of its use and the reason, and shows it beside the current one (E08-L12); a bundle that was signed before the change still passes on another machine; a bundle that was signed with a key that was reported lost is named as doubtful, in the way that the open question on it was answered; the next bundle is signed with the new key; a person who is no administrator is refused, and the change leaves one audit event; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-export-a-run-as-evidence/epic-pyforge-pipeline-workbench-export-a-run-as-evidence.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E08: Export a run as evidence, line 12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-50`, `pyforge-pipeline-workbench:AD-55`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-009

## Notes

- Unknown: the product manager, with the architect, says where a bundle is named as doubtful when the check runs on another machine with `sha256sum` and `ssh-keygen` alone; the architect says by which act an administrator replaces the key, by command or on a page
