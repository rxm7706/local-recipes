---
type: epic
title: "python-agent-platform — the host takes root"
parent: initiative-pyforge-steward
covers: [PLTFRM-CAP-1, PLTFRM-CAP-5, PLTFRM-CAP-6, ACCEL-CAP-1]
sources: []
companions: []
after: []
status: done
risk: low
---

# python-agent-platform — the host takes root

## Description

**Spec binding.** Decomposes `spec-pyforge-unifying-strategy` host platform (`pap:PLTFRM-CAP-1..6`;
merged from `spec-python-agent-platform` by Story 48.8). All open questions resolved
2026-08-14, operator: OCP-first with GKE as a CI portability profile; in-repo at
`src/platform/` per the monorepo goal; ship on py3.12 with py3.14 as a release gate; Docker
AND Podman with rootless Podman as the reference posture. Stories cite `pap:CAP-*` /
`pap:AD-*` directly — the Unifying Spec is the contract; no new FR numbers are minted.
Story 10.4 is conda-forge
feedstock work and per the repo's Rule 1 its dev session MUST invoke the
`conda-forge-expert` skill; it is the py3.14 unblocker and rides in parallel (no deps).

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 10` (ledger key `epic-10`: done).
