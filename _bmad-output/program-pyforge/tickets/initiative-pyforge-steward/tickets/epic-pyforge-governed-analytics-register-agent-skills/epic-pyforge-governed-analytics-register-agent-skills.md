---
type: epic
title: "Register agent skills (pyforge-governed-analytics E05; GOVANL-CAP-5)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-5, GOVANL-REQ-28, GOVANL-REQ-29, GOVANL-REQ-30]
invariants: [INV-10]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: medium
---

# Register agent skills (pyforge-governed-analytics E05; GOVANL-CAP-5)

## Description

Wave 1C, `E05` of the PRD.

## Outcome

A CLI signs in by device flow and fetches a skill.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-10 — One identity: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-5: The product shall register agent skills that a CLI fetches after a device-flow sign-in. (E05)
- GOVANL-REQ-28 (FR-126): skillsctl shall sign a CLI in by the device grant against the IdP. ← GOVANL-CAP-5
- GOVANL-REQ-29 (FR-127): IF the IdP's discovery document lacks a device endpoint, THEN the pre-apply check shall fail and name the Keycloak overlay. ← GOVANL-CAP-5
- GOVANL-REQ-30 (FR-128): Skills shall survive a pod restart on the PVC. ← GOVANL-CAP-5

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 230.1 | skillsctl signs CLIs in by device flow and serves skills | GOVANL-CAP-5, GOVANL-REQ-28, GOVANL-REQ-29, GOVANL-REQ-30 |

## Done when

- A CLI signs in by device flow and fetches a skill.

## Boundaries

- No credentials to other services in skillsctl (AI boundaries).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-5
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
