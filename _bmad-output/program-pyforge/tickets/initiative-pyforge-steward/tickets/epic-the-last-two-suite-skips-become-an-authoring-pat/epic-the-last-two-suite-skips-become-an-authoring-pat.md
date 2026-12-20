---
type: epic
title: "The last two suite skips become an authoring path and an isolated sidecar"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The last two suite skips become an authoring path and an isolated sidecar

## Description

Minted 2026-09-13 from `docs/dreams/suite-scaffold-and-mybmad-sidecar.md`. The
2026-09-06 operator verdict on `spec-bmad-suite-lifecycle` left
`bmad-module-template` and `mybmad-dashboard` at `skip`. This epic flips those
two register rows by Story, not by silent edit: template = authoring tool
beside `bmad-builder`; mybmad = opt-in sidecar on **our Postgres + our OIDC**.
Operator lock the same day: one cluster, **schema `mybmad`** for Prisma; same
Keycloak plane as `/console/`; `src/platform/` grows no second login; mybmad
is not `/console/`. Launcher-local `pg_ctl` + Better Auth is a dev fallback
only. `retired-console-check` stays green. `bmad-dashboard` (member 12) stays
the opt-in marshal VS Code surface. Does not flip any Epic 44 `blocked` key.

## Outcome

Minted 2026-09-13 from `docs/dreams/suite-scaffold-and-mybmad-sidecar.md`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 52` (ledger key `epic-52`: done).
