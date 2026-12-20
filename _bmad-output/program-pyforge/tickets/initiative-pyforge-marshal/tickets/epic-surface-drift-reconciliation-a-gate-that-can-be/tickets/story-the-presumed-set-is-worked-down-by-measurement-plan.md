---
title: '13.6: The presumed set is worked down by measurement'
type: chore
ticket: 6
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As the operator, I want the 994 `[drift-presumed]` entries dispositioned rather than carried, So that the informational channel stays small enough to read and a new entry means something.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `13-6-the-presumed-set-is-worked-down-by-measurement`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: change / M / S-13.2, S-13.5.

### Living CAP citations

- Cited from epics.md: FR-169

## Acceptance Criteria

- Given the 994 entries across four station Specs When each is traced to the commit that last moved it Then the set is partitioned `added` (baseline lag) vs `changed` (the per-file question), and the counts are measured, never estimated — 932 / 62 / 0, with 994/994 traced And every cluster is judged against its own Spec's capabilities, and that judgment is recorded in that Spec's memlog before any stamp — a stamp is honest only after the judgment, and the two orders are indistinguishable in the resulting number And anything moved by a story that is not `done`, or landing outside a contracted capability, is reported rather than stamped (measured: zero such files) And herald's 751 `presentations/` entries (15 deck clusters) are judged against HER-9, which contracts that corpus — not waved through on the strength of being the biggest cluster And no entry is cleared by naming 994 literal paths in a memlog: that satisfies the matcher and records nothing And the four Specs are scoped-stamped individually, each verified to change only its own baseline key And `spec-surface-check` reports 0 findings and 0 `[drift-presumed]`, with a before/after diff proving no gating `[drift]` was absorbed

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the 994 entries across four station Specs | each is traced to the commit that last moved it | the set is partitioned `added` (baseline lag) vs `changed` (the per-file questio | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 13.6 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `435e367cfe` (2026-08-08, "marshal 13.6: the presumed set is worked down by measurement"). Ledger row `13-6-the-presumed-set-is-worked-down-by-measurement: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-surface-drift-reconciliation/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/sprint-status-ledger.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md`, `docs/dashboard/data.js`, `docs/dreams/surface-drift-reconciliation.md`, `scripts/.spec-surface-baseline.json`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 13.6)

As the operator,
I want the 994 `[drift-presumed]` entries dispositioned rather than carried,
So that the informational channel stays small enough to read and a new entry means something.

**Type:** change • **Effort:** M • **Deps:** S-13.2, S-13.5 • **FR/AD:** FR-169

**Added 2026-08-09.** S-13.2 made this set visible for the first time; leaving it standing
would repeat the mistake the Dream was seeded to correct — a number that hardens into terrain.

**Acceptance Criteria:**

**Given** the 994 entries across four station Specs
**When** each is traced to the commit that last moved it
**Then** the set is partitioned `added` (baseline lag) vs `changed` (the per-file question),
and the counts are **measured, never estimated** — 932 / 62 / 0, with **994/994** traced
**And** every cluster is judged against its own Spec's capabilities, and that judgment is
recorded in that Spec's memlog **before** any stamp — a stamp is honest only after the
judgment, and the two orders are indistinguishable in the resulting number
**And** anything moved by a story that is **not** `done`, or landing outside a contracted
capability, is **reported rather than stamped** (measured: zero such files)
**And** herald's 751 `presentations/**` entries (15 deck clusters) are judged against **HER-9**,
which contracts that corpus — not waved through on the strength of being the biggest cluster
**And** no entry is cleared by naming 994 literal paths in a memlog: that satisfies the
matcher and records nothing
**And** the four Specs are scoped-stamped **individually**, each verified to change only its
own baseline key
**And** `spec-surface-check` reports **0 findings and 0 `[drift-presumed]`**, with a
before/after diff proving no gating `[drift]` was absorbed

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-191` (FR-169). Restored: `MARSHL-REQ-191` from `archive-v6/epics.md` line 3062 (Story 13.6's `**FR/AD:**` line: `FR-169`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-240`. Restored: `MARSHL-CAP-240` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-191`, which Story 13.6 covers.
