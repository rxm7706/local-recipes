---
type: epic
title: "Herald in effect (fleet readiness 2026-09-09)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-39, HERALD-CAP-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# Herald in effect (fleet readiness 2026-09-09)

## Description

**Spec binding.** The herald satellites of the **realization gate** — a capability is in effect
when its named success criterion is exercised in the running estate, not when its story merges
(`spec-pyforge-unifying-strategy`; fleet-readiness decision batch 2026-09-09, row **C6**). The
2026-09-09 readiness pass found three of Herald's five Dreams `done` in the ledger and never
exercised: Epic 13's live backend has never run green, Epic 14's deck-QA gate is called by
nothing, and Epic 15's pptx pipeline has never rendered a real station deck. This epic is their
single vessel; steward **Epic 49** carries one index row pointing here, and nothing in this epic
is re-implemented under steward. **HARD boundaries:** no new capability is built — every story
turns on something that already ships; the effect test is Story 49.2's, *"has a caller outside
its own test file"*; `herald-live-demo.yml` stays disabled (a green run against a
`runner.temp` store is not the success signal); no second console, no extra public port.

**Re-scoped 2026-10-10 (operator ruling: "go with option 1, local host").** Story 19.2's host and
store are this machine's local stack (`pyforge-foundry-full-stack`, PostgreSQL 17, loopback only),
no longer `foundry-side`. It stays `blocked` on the steward story that closes DW-13-6-1
(`86-1-deploy-perimeter-renders-the-asgi-application-it-is-given`), which adds `--asgi-application` to `steward deploy perimeter`. When
19.2 lands, this epic closes and steward's index row 49.11 flips to `done` (steward's key, per the
ruling). The HARD boundaries above hold unchanged.

**Gate cleared 2026-10-10.** Steward Story 86.1 landed (PR #2056, merge `7d8ab99e88`, an ancestor of `origin/main`),
and steward's ledger reads it `done`, so Story 19.2 moved `blocked -> backlog` under the ruling's pre-authorisation; its
spec is `ready-for-dev`. The workflow boundary above binds this epic's stories only: once 19.2 lands, Epic 36
(Story 36.1) archives `herald-live-demo.yml` (operator ruling 2026-10-10, "Archive after 19.2").

**Re-scoped again 2026-10-10, later (operator ruling: "Via the sidecar (Recommended)").** The full-stack env cannot run
the host (steward Story 87.2 is retired), and the image env cannot hold herald (`mcp >=2.2.0` against langflow-base's
`mcp <2.0.0`). Story 19.2's host is now the platform host from `platform-dev`, with herald's webhook in the mcp-host
sidecar and the host forwarding to it, both on loopback. It is `blocked` again, on steward Story 87.3
(`87-3-the-host-forwards-herald-s-webhooks-to-the-mcp-host-sidecar`), and flips `blocked -> backlog` once 87.3 is
`done` on main. The HARD boundaries above hold: the sidecar is steward's existing mcp-host process, not a herald
process, and its port is loopback, not public.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 19` (ledger key `epic-19`: done).
