---
type: epic
title: "Gate the routes and catalogue environments (pyforge-governed-analytics E04; GOVANL-CAP-4)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-4, GOVANL-REQ-23, GOVANL-REQ-24, GOVANL-REQ-25, GOVANL-REQ-26, GOVANL-REQ-27]
invariants: [INV-1, INV-10]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Gate the routes and catalogue environments (pyforge-governed-analytics E04; GOVANL-CAP-4)

## Description

Wave 1B, `E04` of the PRD.

## Outcome

A browser and an API client each pass the gateway by group, and a team environment is locked and published.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Zero privilege: This epic shall keep the rule as the PRD states it.
- INV-10 — One identity: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-4: The product shall gate every route by corporate OIDC groups and catalogue team environments. (E04)
- GOVANL-REQ-23 (FR-121): WHEN an unauthenticated browser opens a gated route, the gateway shall redirect it to the IdP and admit it only in an allowed group. ← GOVANL-CAP-4
- GOVANL-REQ-24 (FR-122): The gateway shall admit an API call with a valid bearer JWT from the IdP. ← GOVANL-CAP-4
- GOVANL-REQ-25 (FR-123): IF the groups claim is missing or maps to no allowed group, THEN the gateway shall deny with 403. ← GOVANL-CAP-4
- GOVANL-REQ-26 (FR-124): nebi shall serve behind the gateway and publish a locked workspace to zot. ← GOVANL-CAP-4
- GOVANL-REQ-27 (FR-125): IF nebi is down, THEN image builds and notebook spawns from static images shall still succeed. ← GOVANL-CAP-4

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 229.1 | The gateway admits browsers and API clients by group | GOVANL-CAP-4, GOVANL-REQ-23, GOVANL-REQ-24, GOVANL-REQ-25 |
| 229.2 | nebi catalogues team environments behind the gateway | GOVANL-CAP-4, GOVANL-REQ-26, GOVANL-REQ-27 |

## Done when

- A browser and an API client each pass the gateway by group, and a team environment is locked and published.

## Boundaries

- nebi is a catalogue, never on the spawn path (pyforge-governed-analytics:AD-20).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-4
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
