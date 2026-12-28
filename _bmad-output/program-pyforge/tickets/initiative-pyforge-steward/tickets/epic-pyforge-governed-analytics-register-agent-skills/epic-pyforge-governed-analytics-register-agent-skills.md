---
type: epic
title: "Register agent skills (pyforge-governed-analytics E05; GOVANL-CAP-5)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-5]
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
- E05-L01 (PRD `E05` line 1): This epic shall meet line 1 of `E05` as the PRD states it. ← GOVANL-CAP-5
- E05-L02 (PRD `E05` line 2): This epic shall meet line 2 of `E05` as the PRD states it. ← GOVANL-CAP-5
- E05-L03 (PRD `E05` line 3): This epic shall meet line 3 of `E05` as the PRD states it. ← GOVANL-CAP-5

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 230.1 | skillsctl signs CLIs in by device flow and serves skills | GOVANL-CAP-5, E05-L01, E05-L02, E05-L03 |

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
