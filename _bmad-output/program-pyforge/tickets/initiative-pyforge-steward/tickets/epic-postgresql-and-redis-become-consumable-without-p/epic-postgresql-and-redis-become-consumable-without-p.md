---
type: epic
title: "PostgreSQL and Redis become consumable, without pyforge mandating self-hosting"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# PostgreSQL and Redis become consumable, without pyforge mandating self-hosting

## Description

Minted 2026-09-11 via `bmad-correct-course`
(`sprint-change-proposal-2026-09-11-ad-1-datastores-exception.md`, seeded from
`docs/dreams/platform-datastores-consumed-not-self-hosted.md`, the direct follow-up Epic
50's own Non-goals left open — that effort scoped itself to object storage only). **The AD-1
exception itself is already landed** by this correct-course pass, not a separate story:
`initiative-pyforge-steward.md`'s AD-1 gained a second dated, bounded exception
bullet — PostgreSQL and Redis are permitted **consumed**, never mandatorily **self-hosted**,
the same shape already granted to the identity provider and to object storage. Production
target: Enterprise Managed PostgreSQL and Enterprise Managed Redis on the same Enterprise
Managed OCP cluster that already hosts the platform (operator-confirmed 2026-09-11, not
hypothetical). Stories 51.1-51.3 below decompose the remaining work: a BYO-external-endpoint
overlay for each datastore, and the backup/PITR handoff the Postgres overlay creates. **The
existing self-hosted default is not removed or changed by any of these three stories** — each
adds an additional, opt-in overlay; the bundled StatefulSet/Deployment stays the default for
local dev and for any deployment not opting into the BYO overlay. Does not reopen Kubernetes's
own already-external treatment or any already-shipped feature.

## Outcome

Minted 2026-09-11 via `bmad-correct-course` (`sprint-change-proposal-2026-09-11-ad-1-datastores-exception.md`, seeded from `docs/dreams/platform-datastores-consumed-not-self-hosted.md`, the direct follow-up Epic 50's own Non-goals left open — that effort scoped itself to object storage only).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 51` (ledger key `epic-51`: done).
