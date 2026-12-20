---
title: "33.1: The mason Spec's fold-cut capability text is restored"
type: chore
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/prd-pyforge-mason-2026-07-25/prd-pyforge-mason-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/architecture-pyforge-mason-2026-07-25/architecture-pyforge-mason-2026-07-25.md
  - docs/dreams/pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
---

<intent-contract>

## Intent

**Problem:** The 2026-09-17 mason fold (`e062c19c9d`) rendered multi-line intent and success bullets as their first source line only (8 cut intent/success bullets rejoined). A PRD arrow pointing at such a block says less than the Spec once did.

**Approach:**
- **Memlog first.** A `correction` entry names the fold, the source (`git show e062c19c9d^:<absorbed Spec>/SPEC.md`; the source memlog's `(capability)` entries where the SPEC.md carried none) and the counts.
- **Script render.** `restore_caps.py` rejoins each cut bullet to the full source text and adds the intent/success bullets the fold dropped from a block; the CAP count is asserted unchanged; both `bmad-spec` self-validate passes are logged; a second correction entry records the parser fix the fleet-wide render needed.
- **No CAP minted; no PRD requirement changes.**

Ledger key: `33-1-the-mason-spec-s-fold-cut-capability-text-is-restored`.
Type / Effort / Deps: chore / XS / —.

### Living CAP citations

- **`spec-one-chain-per-station` CHNSTN-CAP-5** (amended): the capability tier a requirement's arrow must land on, now readable.
- **`spec-one-chain-per-station` CHNSTN-CAP-3**: the fold this story corrects.
- **Origin.** the station Dream's Realization log, the 2026-10-26 entry.

## Acceptance Criteria

- **AC1 — Counts.** The restore report (memlog) reads 8 cut intent/success bullets rejoined; the `- **CAP-` line count is unchanged.
- **AC2 — Fidelity.** Each restored bullet equals the pre-fold source text modulo line wrapping; no bullet still ends mid-sentence where the source continued.
- **AC3 — Gates.** `chain-completeness`, `chain-currency` (mason) and `detectors-ci` are green.

## Boundaries & Constraints

**Always:**
- Memlog correction before the render; the script asserts the CAP count; re-stamp PRD, spine and epics in the same commit.

**Never:**
- Never hand-edit `SPEC.md`; never renumber, add or remove a CAP; never change a PRD requirement.

## I/O & Edge-Case Matrix

| Block | Before | After |
|---|---|---|
| cut bullets | first source line | full source text |
| blocks missing intent/success | none | the source's bullets |

</intent-contract>

## Binding

- Parent capabilities: `spec-one-chain-per-station` CHNSTN-CAP-5 (amended) and CHNSTN-CAP-3. No mason CAP is minted.
- Dream: `docs/dreams/pyforge-mason.md` § *Realization log*, the 2026-10-26 entry.
- Epic: Epic 33 (new), minted with this story. `epic-33` and `epic-33-retrospective` are minted with it.
- Ledger key: `33-1-the-mason-spec-s-fold-cut-capability-text-is-restored`.
- Deps: —.
- Minted 2026-10-26 in one chain commit; built in the same PR (the one-PR "every requirement derives from a capability" effort: atlas 41.1, doctor 50.1, herald 47.1, marshal 108.1, mason 33.1, scribe 27.1, steward 111.1, warden 20.1).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-mason pyforge-mason-test` — expected: pass (this story touches no mason code).

**Run before the push (not dispatch gates):**
- `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --json --project pyforge-mason` — expected: no errors (AC3).
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0 (AC3).

## Auto Run Result

Status: done (hand-built in the chain PR; promoted after the independent reviews, inside the PR)
Implementation: `restore_caps.py` over `e062c19c9d^` (memlog correction entries; self-validate passes 1 and 2 logged); PRD, spine and epics re-stamped with § Currency reconciliation — 2026-10-26 (Story 33.1).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 (every requirement derives from a capability) at the operator's rulings of 2026-10-26 ("yes forbid it"; the ruling sheet accepted in full).

- 2026-10-26: promoted to `done` inside the chain PR after the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR.

## Review Triage Log

- 2026-10-26: the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR; no blocker open at promotion.

## Criteria from v6 epics.md (Story 33.1)

As a reader who opens a mason capability to learn what it guarantees,
I want every capability block in `../../../initiative-pyforge-mason.md` to carry the full intent and success the 2026-09-17 fold cut,
So that a PRD arrow's target says what it realizes, and the detector's title-overlap guard reads whole text.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5 (amended 2026-10-26) and CHNSTN-CAP-3 (the station fold procedure); spec-pyforge-mason's capabilities (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-mason/SPEC.md` (8 cut intent/success bullets rejoined; by script from `git show e062c19c9d^`, every id, order and provenance line stable); `.memlog.md`; PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-33-1-the-mason-spec-s-fold-cut-capability-text-is-restored.md`
**Given** at `92fa3edbbd` the fold (`e062c19c9d`) left 8 cut intent/success bullets rejoined
**When** the restore script rejoins each cut bullet to its pre-fold source text (and adds the bullets the fold dropped from the source block)
**Then** every intent and success is the source's full text, and no capability block lacks its intent or success
**And** the capability line count is unchanged; no id, order, provenance line or status moves; `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done
