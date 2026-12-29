---
type: epic
title: "Lock the supply chain (pyforge-governed-analytics E01; GOVANL-CAP-1)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-1, GOVANL-REQ-1, GOVANL-REQ-2, GOVANL-REQ-3, GOVANL-REQ-4, GOVANL-REQ-5, GOVANL-REQ-6, GOVANL-REQ-7, GOVANL-REQ-8, GOVANL-REQ-83, GOVANL-REQ-88]
invariants: [INV-3, INV-8, INV-9, INV-11]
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
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-1: The product shall build every image offline from a locked package set served by the estate's remotes and local channel, listing each image's packages. (E01)
- GOVANL-REQ-1 (FR-99): WHEN Wave 0 starts, every inventory package conda-forge lacks or holds below its floor shall have a CEP-13 recipe for linux-64. ← GOVANL-CAP-1
- GOVANL-REQ-2 (FR-100): The build configuration shall resolve Conda, PyPI, npm and Go only through the remotes the overlay names. ← GOVANL-CAP-1
- GOVANL-REQ-3 (FR-101): IF a solve or fetch reaches a host outside the configured remotes, THEN the build shall fail and name the host. ← GOVANL-CAP-1
- GOVANL-REQ-4 (FR-102): Every image shall build from Containerfile.pixi-ubi9 and a pixi.lock, and write the package-manifest JSON. ← GOVANL-CAP-1
- GOVANL-REQ-5 (FR-103): Every image shall run as an arbitrary UID in group 0 with writable paths group-owned by 0. ← GOVANL-CAP-1
- GOVANL-REQ-6 (FR-104): WHEN bootstrap-vendor.sh runs, each upstream in UPSTREAM.lock.yaml shall vendor at its pinned commit. ← GOVANL-CAP-1
- GOVANL-REQ-7 (FR-105): sync-upstream.sh --verify shall fail on any direct edit under src/. ← GOVANL-CAP-1
- GOVANL-REQ-8 (FR-106): The Makefile shall offer one target per wave image and make verify for boundary, lint and render checks. ← GOVANL-CAP-1
- GOVANL-REQ-83 (FR-181): make verify shall run a dependency licence rule, a vulnerability scan and a static scan. ← GOVANL-CAP-1
- GOVANL-REQ-88 (FR-186): The product shall name GitHub private vulnerability reporting on rxm7706/local-recipes as its security report address. ← GOVANL-CAP-1

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 226.1 | Staged CEP-13 recipes for every package conda-forge lacks or lags | GOVANL-CAP-1, GOVANL-REQ-1 |
| 226.2 | Builds resolve only through the estate's remotes and respect the floors | GOVANL-CAP-1, GOVANL-REQ-2, GOVANL-REQ-3 |
| 226.3 | One Containerfile builds every image and writes its manifest | GOVANL-CAP-1, GOVANL-REQ-4, GOVANL-REQ-5 |
| 226.4 | Upstreams are vendored at pinned commits and kept pristine | GOVANL-CAP-1, GOVANL-REQ-6, GOVANL-REQ-7 |
| 226.5 | The Makefile builds each wave and verifies the tree | GOVANL-CAP-1, GOVANL-REQ-8, GOVANL-REQ-83 |
| 226.6 | Licence, vulnerability and static scans run before the first image | GOVANL-CAP-1, GOVANL-REQ-83, GOVANL-REQ-88 |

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
