---
title: '13.6: The presumed set is worked down by measurement'
type: chore
ticket: 6
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As the operator, I want the 994 `[drift-presumed]` entries dispositioned rather than carried, So that the informational channel stays small enough to read and a new entry means something.

**Approach:** See Surface / Given-When-Then in tickets.toml.

Ledger key: `13-6-the-presumed-set-is-worked-down-by-measurement`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: change / M / S-13.2, S-13.5.

### Living CAP citations

- Cited from tickets.toml: FR-169

## Acceptance Criteria

- Given the 994 entries across four station Specs When each is traced to the commit that last moved it Then the set is partitioned `added` (baseline lag) vs `changed` (the per-file question), and the counts are measured, never estimated — 932 / 62 / 0, with 994/994 traced And every cluster is judged against its own Spec's capabilities, and that judgment is recorded in that Spec's memlog before any stamp — a stamp is honest only after the judgment, and the two orders are indistinguishable in the resulting number And anything moved by a story that is not `done`, or landing outside a contracted capability, is reported rather than stamped (measured: zero such files) And herald's 751 `presentations/` entries (15 deck clusters) are judged against HER-9, which contracts that corpus — not waved through on the strength of being the biggest cluster And no entry is cleared by naming 994 literal paths in a memlog: that satisfies the matcher and records nothing And the four Specs are scoped-stamped individually, each verified to change only its own baseline key And `spec-surface-check` reports 0 findings and 0 `[drift-presumed]`, with a before/after diff proving no gating `[drift]` was absorbed

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the 994 entries across four station Specs | each is traced to the commit that last moved it | the set is partitioned `added` (baseline lag) vs `changed` (the per-file questio | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 13.6 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `435e367cfe` (2026-08-08, "marshal 13.6:
the presumed set is worked down by measurement"). Ledger row `13-6-the-presumed-set-is-worked-down-by-measurement:
done`. **Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git
only — see the landing commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 13.6)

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

## Covers

The entry covers `MARSHL-REQ-191` (FR-169).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-240`. Restored: `MARSHL-CAP-240` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-191`, which Story 13.6 covers.
