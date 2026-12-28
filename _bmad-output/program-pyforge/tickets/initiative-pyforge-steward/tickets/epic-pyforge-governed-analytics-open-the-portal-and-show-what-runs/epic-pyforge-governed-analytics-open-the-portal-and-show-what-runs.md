---
type: epic
title: "Open the portal and show what runs (pyforge-governed-analytics E06; GOVANL-CAP-6)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-6, GOVANL-REQ-31, GOVANL-REQ-32, GOVANL-REQ-33, GOVANL-REQ-34, GOVANL-REQ-35, GOVANL-REQ-36, GOVANL-REQ-80, GOVANL-REQ-81, GOVANL-REQ-82]
invariants: [INV-7, INV-10]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Open the portal and show what runs (pyforge-governed-analytics E06; GOVANL-CAP-6)

## Description

Wave 1D, `E06` of the PRD.

## Outcome

UJ-1 and UJ-6 pass with each flag ON and OFF.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Flags are runtime only: This epic shall keep the rule as the PRD states it.
- INV-10 — One identity: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-6: The product shall give users a portal behind corporate sign-in and show operators which packages run in each pod. (E06)
- GOVANL-REQ-31 (FR-129): WHEN enable_nebari_oidc_sso is ON, Django shall sign users in through the IdP. ← GOVANL-CAP-6
- GOVANL-REQ-32 (FR-130): WHEN enable_nebari_oidc_sso is OFF, the legacy login shall work unchanged. ← GOVANL-CAP-6
- GOVANL-REQ-33 (FR-131): WHEN enable_nebari_portal_nav is ON, the portal shall show only tiles the user's groups allow; WHEN OFF, the existing navigation. ← GOVANL-CAP-6
- GOVANL-REQ-34 (FR-132): WHEN enable_nebi_pkg_inventory is ON, the inventory shall list per pod the packages of its manifest, read through a read-only API role. ← GOVANL-CAP-6
- GOVANL-REQ-35 (FR-133): The inventory shall mark a pod whose manifest differs from its lock. ← GOVANL-CAP-6
- GOVANL-REQ-36 (FR-134): IF the API read is denied or times out, THEN the inventory shall say so and return 200, not an error page. ← GOVANL-CAP-6
- GOVANL-REQ-80 (FR-178): IF a state-changing portal request lacks a CSRF token, THEN the portal shall refuse it. ← GOVANL-CAP-6
- GOVANL-REQ-81 (FR-179): The portal CSRF test shall fail when a state-changing request omits the token. ← GOVANL-CAP-6
- GOVANL-REQ-82 (FR-180): A signed-in portal session shall expire after 12 hours. ← GOVANL-CAP-6

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 231.1 | The portal signs users in through the corporate IdP behind a switch | GOVANL-CAP-6, GOVANL-REQ-31, GOVANL-REQ-32, GOVANL-REQ-80, GOVANL-REQ-81, GOVANL-REQ-82 |
| 231.2 | The portal shows only the tiles a user's groups allow | GOVANL-CAP-6, GOVANL-REQ-33 |
| 231.3 | The inventory shows the packages of every running pod | GOVANL-CAP-6, GOVANL-REQ-34, GOVANL-REQ-35, GOVANL-REQ-36 |

## Done when

- UJ-1 and UJ-6 pass with each flag ON and OFF.

## Boundaries

- Plugins and flags only; the existing Django core is not edited.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-6
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
