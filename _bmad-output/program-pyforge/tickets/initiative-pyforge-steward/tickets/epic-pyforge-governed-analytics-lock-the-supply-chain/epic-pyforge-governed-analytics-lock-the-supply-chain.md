---
type: epic
title: "Lock the supply chain (pyforge-governed-analytics E01; GOVANL-CAP-1)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-1]
invariants: [INV-3, INV-8, INV-9]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Lock the supply chain (pyforge-governed-analytics E01; GOVANL-CAP-1)

## Description

Wave 0, `E01` of the PRD.

## Outcome

Every image of Waves 1–2 builds offline from a lock against the mirrors and lists its packages.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-3 — No public pulls: This epic shall keep the rule as the PRD states it.
- INV-8 — Pristine upstream: This epic shall keep the rule as the PRD states it.
- INV-9 — Listed images: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-1: The product shall build every image offline from a locked package set served by the estate's remotes and local channel, listing each image's packages. (E01)
- E01-L01 (PRD `E01` line 1): This epic shall meet line 1 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L02 (PRD `E01` line 2): This epic shall meet line 2 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L03 (PRD `E01` line 3): This epic shall meet line 3 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L04 (PRD `E01` line 4): This epic shall meet line 4 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L05 (PRD `E01` line 5): This epic shall meet line 5 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L06 (PRD `E01` line 6): This epic shall meet line 6 of `E01` as the PRD states it. ← GOVANL-CAP-1
- E01-L07 (PRD `E01` line 7): This epic shall meet line 7 of `E01` as the PRD states it. ← GOVANL-CAP-1

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 226.1 | Staged CEP-13 recipes for every package conda-forge lacks or lags | GOVANL-CAP-1, E01-L01 |
| 226.2 | Builds resolve only through the estate's remotes and respect the floors | GOVANL-CAP-1, E01-L02, E01-L03 |
| 226.3 | One Containerfile builds every image and writes its manifest | GOVANL-CAP-1, E01-L04, E01-L05 |
| 226.4 | Upstreams are vendored at pinned commits and kept pristine | GOVANL-CAP-1, E01-L06 |
| 226.5 | The Makefile builds each wave and verifies the tree | GOVANL-CAP-1, E01-L07 |

## Done when

- Every image of Waves 1–2 builds offline from a lock against the mirrors and lists its packages.

## Boundaries

- Non-goal: writing recipe files here; the companion recipes PR writes them (operator steer 4).
- Non-goal: opening a feedstock PR; each bump is an operator call.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-1
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
