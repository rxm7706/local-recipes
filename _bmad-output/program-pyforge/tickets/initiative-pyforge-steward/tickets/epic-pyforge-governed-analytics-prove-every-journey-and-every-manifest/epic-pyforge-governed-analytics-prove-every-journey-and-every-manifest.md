---
type: epic
title: "Prove every journey and every manifest (pyforge-governed-analytics E02; GOVANL-CAP-2)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-2, GOVANL-REQ-9, GOVANL-REQ-10, GOVANL-REQ-11, GOVANL-REQ-12, GOVANL-REQ-13, GOVANL-REQ-14, GOVANL-REQ-15, GOVANL-REQ-16, GOVANL-REQ-17, GOVANL-REQ-18, GOVANL-REQ-84, GOVANL-REQ-85, GOVANL-REQ-86]
invariants: [INV-1, INV-5, INV-6, INV-12]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Prove every journey and every manifest (pyforge-governed-analytics E02; GOVANL-CAP-2)

## Description

Wave 0, `E02` of the PRD.

## Outcome

An empty feature runs red against a target, every base manifest is admitted under restricted-v2, and a missing overlay key is refused by name.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Zero privilege: This epic shall keep the rule as the PRD states it.
- INV-5 — User code isolated: This epic shall keep the rule as the PRD states it.
- INV-6 — Core/overlay boundary: This epic shall keep the rule as the PRD states it.
- INV-12 — Acceptance first: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-2: The product shall prove every user journey by automated acceptance scenarios, admit every manifest under restricted-v2 and refuse any overlay that breaks its contract. (E02)
- GOVANL-REQ-9 (FR-107): The harness shall run every .feature file against a --target of ci, microshift, deployed-test, deployed or local. ← GOVANL-CAP-2
- GOVANL-REQ-10 (FR-108): The harness shall report every scenario that lacks a Story, level, priority or flag-state tag, and fail the run. ← GOVANL-CAP-2
- GOVANL-REQ-11 (FR-109): In CI, a Keycloak realm shall stand in for the IdP with a device grant, a client-credentials client and test users in named groups. ← GOVANL-CAP-2
- GOVANL-REQ-12 (FR-110): Every rendered manifest of the base and each overlay shall be admitted under restricted-v2 in a client test namespace on a real cluster. ← GOVANL-CAP-2
- GOVANL-REQ-13 (FR-111): IF a manifest sets a fixed UID, privilege, a capability or a cluster-scoped kind, THEN the admission tier shall fail and name it. ← GOVANL-CAP-2
- GOVANL-REQ-14 (FR-112): A schema shall list every overlay key. ← GOVANL-CAP-2
- GOVANL-REQ-15 (FR-113): The pre-apply check shall refuse a missing or malformed overlay key by name. ← GOVANL-CAP-2
- GOVANL-REQ-16 (FR-114): IF an estate-specific value appears outside deploy/overlays/estate/, THEN the boundary check shall fail with file and line. ← GOVANL-CAP-2
- GOVANL-REQ-17 (FR-115): The single-namespace overlay shall render the same workload-runner account and NetworkPolicies as the two-namespace base. ← GOVANL-CAP-2
- GOVANL-REQ-18 (FR-116): The base shall create workload-runner without a token mount, default-deny NetworkPolicies and the CA bundle. ← GOVANL-CAP-2
- GOVANL-REQ-84 (FR-182): WHEN release v1 is gated, the operator shall run the acceptance suite on the deployed estate and walk each journey by hand once. ← GOVANL-CAP-2
- GOVANL-REQ-85 (FR-183): The rehearsal shall include an NFR-9 disaster-recovery rehearsal. ← GOVANL-CAP-2
- GOVANL-REQ-86 (FR-184): WHEN the NFR-9 rehearsal cannot run, the rehearsal record shall say why it waits. ← GOVANL-CAP-2

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 227.1 | The acceptance harness runs every feature against a target | GOVANL-CAP-2, GOVANL-REQ-9, GOVANL-REQ-10 |
| 227.2 | Test identities and sign-in helpers stand in for the IdP | GOVANL-CAP-2, GOVANL-REQ-11 |
| 227.3 | The admission tier proves every manifest under restricted-v2 | GOVANL-CAP-2, GOVANL-REQ-12, GOVANL-REQ-13 |
| 227.4 | The overlay contract refuses a broken overlay | GOVANL-CAP-2, GOVANL-REQ-14, GOVANL-REQ-15, GOVANL-REQ-16, GOVANL-REQ-17 |
| 227.5 | The base creates the isolation every workload needs | GOVANL-CAP-2, GOVANL-REQ-18 |
| 227.6 | The operator rehearses the deployed estate by hand once | GOVANL-CAP-2, GOVANL-REQ-84, GOVANL-REQ-85, GOVANL-REQ-86 |

## Done when

- An empty feature runs red against a target, every base manifest is admitted under restricted-v2, and a missing overlay key is refused by name.

## Boundaries

- Non-goal: screenshot diffing (pyforge-governed-analytics:AD-13).
- CRC is not used in CI (pyforge-governed-analytics:AD-14).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-2
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md

## Notes

- Decision: 2026-12-28 — operator Ask 5: CI starts no privileged container; `--target microshift` talks to a client test namespace on a real cluster. GOVANL-REQ-12 is restated. Ask 6: until IAM issues the deployed identities, `deployed` scenarios stay unrun while `ci`, `microshift` and `local` run.
