---
title: '13.5: A Spec cannot declare a surface it has no contract for'
type: chore
ticket: 5
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As the operator, I want a governed Spec with no `.memlog.md` reported by name, So that a surface whose contract can never move stops passing as green.

**Approach:** See Surface / Given-When-Then in tickets.toml.

Ledger key: `13-5-a-spec-cannot-declare-a-surface-it-has-no-contract-for`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: change / M / S-13.1, S-13.2.

### Living CAP citations

- Cited from tickets.toml: FR-168

## Acceptance Criteria

- Given a spec that governs ≥1 tracked file under the default `surface-drift: memlog` mode When its `.memlog.md` does not exist Then a gating `[drift-blind]` finding names the spec, its governed-file count, and the path the memlog belongs at — because `contract_hash()` returns `""`, so the contract can never move and the "reconcile the spec" remedy the detector prints is unreachable And a spec governing zero files, a `surface-drift: exempt` spec, and a `surface-drift: sentinel:<path>` spec each report nothing — none of them can go blind And `[drift-blind]` gates even though `[drift-presumed]` does not: presumed reconciliation is *unproven* over historical entries nobody can retro-name, blindness is *structurally impossible* and clears by creating one file And the detector never creates the memlog it checks for — a self-clearing finding is not a finding, and it would author a decision record nobody decided And the 7 live instances (396 governed files: mason/spec-conda-forge-expert-rebuild 370, herald/spec-herald-moments-2-4-live-backend 18, four marshal specs 7, steward/spec-unified-container 1) are dispositioned by writing each memlog and scoped-stamping its baseline in the same change — a new memlog moves the contract hash off `""`, so stamping later would silently downgrade that spec's next drift from gating `[drift]` to informational `[drift-presumed]` And a before/after finding diff proves no `[drift]` became `[drift-presumed]` as a side effect of the seven memlogs And a mutation test proves the guard both ways: deleting a governed fixture's memlog reds the new test, and removing the check re-greens it

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| a spec that governs ≥1 tracked file under the default `surface-drift: memlog` mo | its `.memlog.md` does not exist | a gating `[drift-blind]` finding names the spec, its governed-file count, and th | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 13.5 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `872ebfb066` (2026-08-08, "marshal 13.5: a
Spec cannot declare a surface it has no contract for"). Ledger row
`13-5-a-spec-cannot-declare-a-surface-it-has-no-contract-for: done`. **Verification:** the station's `verify_commands`
ran in the landing session; the durable record here is git only — see the landing commit(s) above. **Follow-up review
recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 13.5)

As the operator,
I want a governed Spec with no `.memlog.md` reported by name,
So that a surface whose contract can never move stops passing as green.

**Type:** change • **Effort:** M • **Deps:** S-13.1, S-13.2 • **FR/AD:** FR-168

**Added 2026-08-09**, reopening a `done` epic. Found by *operating* the gate S-13.1..S-13.4
turned green: two Specs shipped drift-blind two days apart, and the fleet sweep that followed
found seven. Same Spec, same disease, so it belongs here rather than in a new epic.

**Acceptance Criteria:**

**Given** a spec that governs ≥1 tracked file under the default `surface-drift: memlog` mode
**When** its `.memlog.md` does not exist
**Then** a **gating** `[drift-blind]` finding names the spec, its governed-file count, and the
path the memlog belongs at — because `contract_hash()` returns `""`, so the contract can never
move and the "reconcile the spec" remedy the detector prints is unreachable
**And** a spec governing **zero** files, a `surface-drift: exempt` spec, and a
`surface-drift: sentinel:<path>` spec each report **nothing** — none of them can go blind
**And** `[drift-blind]` gates even though `[drift-presumed]` does not: presumed reconciliation
is *unproven* over historical entries nobody can retro-name, blindness is *structurally
impossible* and clears by creating one file
**And** the detector never creates the memlog it checks for — a self-clearing finding is not a
finding, and it would author a decision record nobody decided
**And** the 7 live instances (**396 governed files**: mason/spec-conda-forge-expert-rebuild
**370**, herald/spec-herald-moments-2-4-live-backend **18**, four marshal specs **7**,
steward/spec-unified-container **1**) are dispositioned by writing each memlog **and**
scoped-stamping its baseline in the **same** change — a new memlog moves the contract hash off
`""`, so stamping later would silently downgrade that spec's next drift from gating `[drift]`
to informational `[drift-presumed]`
**And** a before/after finding diff proves no `[drift]` became `[drift-presumed]` as a side
effect of the seven memlogs
**And** a mutation test proves the guard both ways: deleting a governed fixture's memlog reds
the new test, and removing the check re-greens it

## Covers

The entry covers `MARSHL-REQ-190` (FR-168).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-241`. Restored: `MARSHL-CAP-241` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-190`, which Story 13.5 covers.
