---
title: '121.5: The host, platform and portals get their foundry contract'
type: chore
ticket: 5
created: '2026-11-10'
status: blocked
flag-exempt: docs-only
difficulty: easy
story: 121.5
spec: foundry-capability-ledger
surface:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-121-5-the-host-platform-and-portals-get-their-foundry-contract.md
context:
  - docs/dreams/pyforge-unifying-strategy.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/modes.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/extract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
warnings: []
deferred: []
declared_low_risk: false
---

> **Minted blocked 2026-11-10 — never dispatch until the operator flips it.** Blocking condition: the operator's
> ruling on the host after Launch (the second addendum of `docs/dreams/pyforge-unifying-strategy.md` § Realization log,
> ruling 3). This Story is the expiry anchor `"steward:121.5"`; an agent never flips its ledger key.

<intent-contract>

## Intent

**Problem:** Ruling 3: host, platform and portal capabilities are A-only with a Story as their expiry, and no such Story existed. This is the expiry anchor ("steward:121.5") of about 90 ledger rows and of case `k-no-host`. Minted `blocked`; nothing is built.

**Approach:** None until the operator flips the key. When flipped: a dated Dream entry and a Spec decide per group whether B rebuilds it or A keeps it, and every ledger row that expires on "steward:121.5" is re-decided in that change.

Ledger key: `121-5-the-host-platform-and-portals-get-their-foundry-contract`. Type / Effort / Deps: docs / S / —.

### Living CAP citations

- **`spec-foundry-capability-ledger`** — fcl:CAPBLT-CAP-1 (schema v1 and the written rules) and fcl:CAPBLT-CAP-2 (the refusals and the expiry clock), amended 2026-11-10 and re-derived at mint.

## Boundaries & Constraints

**Always:**
- Blocking condition: the operator's ruling on the host after Launch.

**Never:**
- Never flip the ledger key off `blocked`: Epic 44 minted its stories blocked the same way, and only the operator flips one.
- Never dispatch this story.

## Acceptance Criteria

- **AC1 — the key exists and is blocked.** Expected: 1.
  ```bash
  grep -c '^  121-5-the-host-platform-and-portals-get-their-foundry-contract: blocked$' _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml
  ```
- **AC2 — the story spec says why it waits and declares its type.** Expected: 3.
  ```bash
  grep -c "^status: 'blocked'$\|^type: 'docs'$\|^flag-exempt: docs-only$" _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-cutover-control-plane-tells-the-truth-one-ge/tickets/story-the-host-platform-and-portals-get-their-foundry-plan.md
  ```
- **AC3 — ledger hygiene and the flag gate.** Expected: exit 0.
  ```bash
  pixi run -e pyforge-guild story-status-check && pixi run -e pyforge-guild ledger-regression-check && pixi run -e pyforge-guild flag-gate-check
  ```

</intent-contract>

## Binding

Parent: `spec-foundry-capability-ledger` fcl:CAPBLT-CAP-1

- Dream: `docs/dreams/pyforge-unifying-strategy.md` § Realization log (the 2026-11-10 entry, its addendum, its second addendum and the mint entry) and `docs/dreams/pyforge-steward.md` § *2026-11-10 — Cutover readiness: the steward Spec, suite and shared surfaces tell the truth*.
- Epic: Epic 121.
- Ledger key: `121-5-the-host-platform-and-portals-get-their-foundry-contract` (`blocked` at mint).
- Deps: —.
- Surface: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-cutover-control-plane-tells-the-truth-one-ge/tickets/story-the-host-platform-and-portals-get-their-foundry-plan.md`.
- Minted 2026-11-10 by the cutover-readiness mint (control-plane unit), one PR from branch `cutover-readiness-2026-11-10`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild story-status-check` — expected: exit 0.

## Notes

- Mint-only in the 2026-11-10 PR: its epics.md block, its `blocked` ledger key and this spec; no build wave runs it.

## Criteria from v6 epics.md (Story 121.5)

As the operator,
I want the host, the platform services, the eight portals and the query plane to get their foundry contract after Launch,
So that every ledger row that expires on "steward:121.5" is re-decided in one change.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** spec-foundry-capability-ledger fcl:CAPBLT-CAP-1 (the expiry anchor of rule 3) • no FR, no AD
**Flag:** none (`type: docs`, `flag-exempt: docs-only`; when the operator flips it, its spec re-declares)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-cutover-control-plane-tells-the-truth-one-ge/tickets/story-the-host-platform-and-portals-get-their-foundry-plan.md`
**Spec:** `planning-artifacts/specs/spec-121-5-the-host-platform-and-portals-get-their-foundry-contract.md`
**Given** ruling 3 makes host, platform and portal capabilities A-only with a Story as their expiry, and no such Story existed
**When** the operator flips this story after Launch, and a dated Dream entry and a Spec decide per group (host, platform services, the eight portals, the query plane) whether B rebuilds it or A keeps it
**Then** every ledger row that expires on "steward:121.5", and case `k-no-host`, is re-decided in that change
**And** until then the key stays `blocked`; its blocking condition is the operator's ruling on the host after Launch, and an agent never flips it
**Status:** blocked

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CAPBLT-CAP-1`. Restored on the evidence of `archive-v6/epics.md` line 9440, the archived Story 121.5's `**FR/AD:**` field: spec-foundry-capability-ledger fcl:CAP-1 (the expiry anchor of rule 3) • no FR, no AD
