---
type: epic
title: "Every pre-rule steward runtime capability sits behind a kill switch (8 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-4, STEWRD-CAP-6, STEWRD-CAP-107, STEWRD-CAP-108, STEWRD-CAP-114, STEWRD-CAP-154, STEWRD-CAP-158]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every pre-rule steward runtime capability sits behind a kill switch (8 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the STEWRD-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code). Three shapes: a verb switch, an invariant switch (the dependent verb refuses, the defect never reopens; ruling R3) and a behaviour switch (the pre-rule behaviour at one read site). Each key carries its clock from 2026-10-26; Story 114.9 (backlog) retires them on 2027-01-24 (Q4; ruling R5). Rows: `spec-pyforge-steward` STEWRD-CAP-4, STEWRD-CAP-6, STEWRD-CAP-107, STEWRD-CAP-108, STEWRD-CAP-114, STEWRD-CAP-154, STEWRD-CAP-158; `spec-pyforge-unifying-strategy` UNIFY-CAP-6.
**HARD boundaries:**
- Keys are read only through `pyforge.core.flags` or `django_pyforge.flags`, spelled literally; one tree, no second reader.
- No station exit code changes: a refusal is the usage code 2.
- No done story spec is rewritten; the inventory is regenerated.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the STEWRD-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code).

## Requirements

- STEWRD-CAP-4: `steward budget` shall let an operator declare and query a machine-readable resource ceiling and get an honest spend signal, never a fabricated number.
- STEWRD-CAP-6: The nine Frames shall carry a bare `type: frame`, and `upstream-pin.yaml` names the upstream head SHAs conformed to, re-pinned only with a memlog line.
- STEWRD-CAP-107: `steward workspace clean` shall remove scratch worktrees whose branch has merged, archiving rather than deleting them, as `bmad-loop clean` does.
- STEWRD-CAP-108: `ls`, `status` and `clean` shall operate only on the worktrees the tool created, never seeing Marshal's loop-home worktrees.
- STEWRD-CAP-114: An adopter shall receive a production-shaped runtime: a multi-worker ASGI topology, a container stack with shared cross-worker state, and a TLS-terminating, network-policy-enforcing edge.
- STEWRD-CAP-154: `.pre-commit-config.yaml` shall carry a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers and a `pre-push` hook that runs `pr-preflight`.
- STEWRD-CAP-158: Every git read of a workspace's recorded source `origin/<b>` shall name the full ref `refs/remotes/origin/<b>`.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-4, STEWRD-CAP-6, STEWRD-CAP-107, STEWRD-CAP-108, STEWRD-CAP-114, STEWRD-CAP-154, STEWRD-CAP-158 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 114` (ledger key `epic-114`: in-progress).
