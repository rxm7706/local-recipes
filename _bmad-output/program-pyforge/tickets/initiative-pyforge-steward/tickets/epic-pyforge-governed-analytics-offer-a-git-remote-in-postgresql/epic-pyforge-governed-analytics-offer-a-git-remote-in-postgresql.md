---
type: epic
title: "Offer a git remote in PostgreSQL (optional) (pyforge-governed-analytics E07; GOVANL-CAP-7)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-7, GOVANL-REQ-37, GOVANL-REQ-38, GOVANL-REQ-39, GOVANL-REQ-40]
invariants: [INV-7, INV-11]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: medium
---

# Offer a git remote in PostgreSQL (optional) (pyforge-governed-analytics E07; GOVANL-CAP-7)

## Description

Wave 1E, `E07` of the PRD.

## Outcome

Clone and push work with the flag ON; nothing exists with it OFF.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Flags are runtime only: This epic shall keep the rule as the PRD states it.
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-7: The product shall offer, when switched on, a git remote stored in plain PostgreSQL tables. (E07)
- GOVANL-REQ-37 (FR-135): WHEN enable_pg_git_remote is ON, clone and push over smart HTTP shall work against the gitstore schema. ← GOVANL-CAP-7
- GOVANL-REQ-38 (FR-136): WHEN enable_pg_git_remote is OFF, the git endpoints shall return 404. ← GOVANL-CAP-7
- GOVANL-REQ-39 (FR-137): WHEN enable_pg_git_remote is OFF, the product shall leave no gitstore object. ← GOVANL-CAP-7
- GOVANL-REQ-40 (FR-138): Each repository shall admit push only to its owning group via OIDC bearer. ← GOVANL-CAP-7

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 232.1 | A git remote in plain PostgreSQL tables behind a switch | GOVANL-CAP-7, GOVANL-REQ-37, GOVANL-REQ-38, GOVANL-REQ-39, GOVANL-REQ-40 |

## Done when

- Clone and push work with the flag ON; nothing exists with it OFF.

## Boundaries

- No PostgreSQL extension and no DBA ticket (BRD § 2.4).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-7
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
