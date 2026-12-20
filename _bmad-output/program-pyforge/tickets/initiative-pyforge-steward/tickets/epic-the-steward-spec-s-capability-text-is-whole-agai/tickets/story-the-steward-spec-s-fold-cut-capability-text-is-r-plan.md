---
title: "111.1: The steward Spec's fold-cut capability text is restored, and the foundry inherits the amended rule"
type: chore
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/foundry/capability-ledger.yaml
---

<intent-contract>

## Intent

**Problem:** The 2026-09-17 steward fold (`97e0816ad2`) rendered 23 capabilities with the placeholder title `from spec-<old>` (STEWRD-CAP-1..STEWRD-CAP-4, steward's own duties, among them), wrote 'See absorbed Spec memlog' into 29 bullets, cut 147 bullets at their first source line and joined 15 `verified:` sub-bullets onto success lines. The chain standard pyforge-foundry inherits (`spec-foundry-regenerate-not-fold` CAP-7) named FR ← CAP in its pre-amendment form, so B would have inherited the 2026-10-25 exception. And three CAPs minted in this effort need their ledger rows.

**Approach:**
- **Restore the Spec text.** A `correction` entry names the fold, the source and the counts; a `decision` entry carries the 14 authored titles; `restore_caps.py` over `97e0816ad2^` (SPEC.md blocks; the source memlog's `(capability)` entry where the SPEC.md carried only a status paragraph) rejoins the cut bullets, restores the placeholders, restores 9 titles from source lines, takes the 14 authored titles, and splits the 15 joined `verified:` sub-bullets back out; three correction entries record the render and its parser fixes; both `bmad-spec` self-validate passes are logged.
- **The foundry inherits the amendment.** A STEWRD-CAP-7 event on `spec-foundry-regenerate-not-fold`'s memlog: the chain standard B inherits is amended, not excepted — a requirement cites defined CAPs only, a Constraint reaches code through an AD, only capabilities cross through the ledger; the eight station Specs keep their ids; no Epic 44 key moves; `spec-pyforge-unifying-strategy` carries no FR rule and is untouched.
- **The ledger.** Rows for `pyforge-atlas:ATLAS-CAP-72`, `pyforge-doctor:DOCTOR-CAP-92` and `pyforge-doctor:DOCTOR-CAP-93`, each `mode: rebuild` (ruling (e)); `updated:` bumped.
- **`type: chore`, no flag.** Planning artifacts only; built in the chain PR.

Ledger key: `111-1-the-steward-spec-s-fold-cut-capability-text-is-restored-and-the-foundry-inherits-the-amended-rule`.
Type / Effort / Deps: chore / M / —.

### Living CAP citations

- **`spec-one-chain-per-station` CHNSTN-CAP-5** (amended), **CHNSTN-CAP-3** and **CHNSTN-CAP-7**: the rule, the fold this story corrects, and the on-ramp this story updates.
- **`spec-foundry-regenerate-not-fold` REGEN-CAP-5**: B's starting five-fields, under which B inherits the amended form (re-keyed 2026-11-25 by Story 138.1 from `STEWRD-CAP-7`, which that Spec never defined; its memlog's `STEWRD-CAP-7` entries are `spec-one-chain-per-station` CHNSTN-CAP-7's).
- **`spec-foundry-capability-ledger` CAPBLT-CAP-2**: every minted CAP classified from the extract; three rows added.
- **Origin.** `docs/dreams/pyforge-steward.md` Realization log, the 2026-10-26 entry.

## Acceptance Criteria

- **AC1 — No placeholder.** `grep -c ' — from spec-' SPEC.md` is 0 (was 23) and `grep -c 'ee absorbed Spec memlog' SPEC.md` is 0 (was 29).
- **AC2 — Counts.** 168 `- **CAP-n —` capability lines before and after; the restore report reads 9 titles restored, 14 authored, 29 placeholder bullets restored, 147 rejoined, 15 split; `grep -c '^  - \*\*verified:\*\*' SPEC.md` is 15 more than before and no success line contains `- **verified:**`.
- **AC3 — The foundry memlog.** `../../../.memlog.md` ends with a 2026-10-26 STEWRD-CAP-7 event naming the amended rule; no Epic 44 ledger key moved (`git diff` on the steward ledger shows only this story's keys).
- **AC4 — The ledger.** `docs/foundry/capability-ledger.yaml` has the three rows with `mode: rebuild`; `pixi run -e pyforge-guild capability-ledger-check` exits 0.
- **AC5 — Gates.** `chain-completeness`, `chain-currency` (steward) and `detectors-ci` are green; the independent review reads every authored title.

## Boundaries & Constraints

**Always:**
- Memlog decision before the render; the script asserts the CAP count; re-stamp PRD, spine and epics in the same commit; classify every minted CAP in the same PR.

**Never:**
- Never hand-edit `SPEC.md`; never renumber, add or remove a steward CAP; never flip an Epic 44 key; never change a PRD requirement.

## I/O & Edge-Case Matrix

| Block | Before | After |
|---|---|---|
| 23 placeholder titles (STEWRD-CAP-1..4, 73, 74, 104..108, 124..126, …) | `from spec-…` | 9 source titles, 14 authored |
| 29 'See absorbed' bullets | placeholder | source text |
| 147 cut bullets | first source line | full source text |
| 15 success lines | joined `- **verified:**` text | success + its own `verified:` bullet |
| foundry memlog | STEWRD-CAP-7 line of 2026-09-17 | + 2026-10-26 STEWRD-CAP-7 event (amended rule) |
| capability ledger | no rows for STEWRD-CAP-72/92/93 | three `rebuild` rows |

</intent-contract>

## Binding

- Parent capabilities: `spec-one-chain-per-station` CHNSTN-CAP-5 (amended), CHNSTN-CAP-3, CHNSTN-CAP-7; `spec-foundry-regenerate-not-fold` REGEN-CAP-5; `spec-foundry-capability-ledger` CAPBLT-CAP-2. No steward CAP is minted.
- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, the 2026-10-26 entry.
- Epic: Epic 111 (new), minted with this story (draft PR #2274 claims Epic 109; Epic 110 is Story 110.1's). `epic-111` and `epic-111-retrospective` are minted with it.
- Ledger key: `111-1-the-steward-spec-s-fold-cut-capability-text-is-restored-and-the-foundry-inherits-the-amended-rule`.
- Deps: —.
- Minted 2026-10-26 in one chain commit; built in the same PR (the one-PR "every requirement derives from a capability" effort: atlas 41.1, doctor 50.1, herald 47.1, marshal 108.1, mason 33.1, scribe 27.1, steward 111.1, warden 20.1).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (this story touches no steward code).

**Run before the push (not dispatch gates):**
- `grep -c ' — from spec-' _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` — expected: `0` (AC1).
- `grep -c '^- \*\*CAP-[0-9]* —' _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` — expected: `168` (AC2).
- `pixi run -e pyforge-guild capability-ledger-check` — expected: exit 0 (AC4).
- `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --json --project pyforge-steward` — expected: no errors (AC5).
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0 (AC5).

## Auto Run Result

Status: done (hand-built in the chain PR; promoted after the independent reviews, inside the PR)
Implementation: `restore_caps.py` over `97e0816ad2^` (three correction entries, the authored-text decision, self-validate passes 1 and 2 logged); the foundry memlog's STEWRD-CAP-7 event; the three capability-ledger rows; PRD, spine and epics re-stamped with § Currency reconciliation — 2026-10-26 (Story 111.1).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 (every requirement derives from a capability) at the operator's rulings of 2026-10-26 ("yes forbid it"; the ruling sheet accepted in full).

- 2026-10-26: promoted to `done` inside the chain PR after the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR.

## Review Triage Log

- 2026-10-26: the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR; no blocker open at promotion.

## Criteria from v6 epics.md (Story 111.1)

As a reader who opens a steward capability to learn what it guarantees, and the foundry that inherits the chain standard,
I want every capability block in `../../../initiative-pyforge-steward.md` to carry a real title and its full text, the `spec-foundry-regenerate-not-fold` memlog to name the amended rule as B's starting discipline, and the capability ledger to classify every CAP the one-PR effort mints,
So that a requirement's arrow lands on text that says what it guarantees, pyforge-foundry re-derives its PRDs under the amended rule rather than the exception it reversed, and no minted CAP is unclassified (`fcl` STEWRD-CAP-2 makes that HARD).

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5 (amended 2026-10-26), spec-one-chain-per-station CHNSTN-CAP-3 and CHNSTN-CAP-7 (the foundry on-ramp); spec-foundry-regenerate-not-fold REGEN-CAP-5 (B's starting five-fields, recorded under spec-one-chain-per-station CHNSTN-CAP-7; Story 138.1); spec-foundry-capability-ledger CAPBLT-CAP-2 (every minted CAP classified); spec-pyforge-steward STEWRD-CAP-1..STEWRD-CAP-168 (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-steward/SPEC.md` (23 placeholder titles `from spec-…` replaced — 9 restored from the pre-fold source line, 14 authored from the capability's intent; 29 'See absorbed Spec memlog' bullets restored from the source; 147 cut bullets rejoined; 15 `verified:` sub-bullets the fold had joined onto a success line split back out — by script from `git show 97e0816ad2^`, every id stable); `.memlog.md`; `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` (the STEWRD-CAP-7 event: the chain standard B inherits is amended, not excepted); `docs/foundry/capability-ledger.yaml` (rows `pyforge-atlas:ATLAS-CAP-72`, `pyforge-doctor:DOCTOR-CAP-92`, `pyforge-doctor:DOCTOR-CAP-93`, all `rebuild`; `updated:`); PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-111-1-the-steward-spec-s-fold-cut-capability-text-is-restored-and-the-foundry-inherits-the-amended-rule.md`
**Given** at `92fa3edbbd` 23 steward CAP titles read `from spec-<old>` (including STEWRD-CAP-1..STEWRD-CAP-4, its four duties), 29 bullets read 'See absorbed Spec memlog and git history.', 147 end mid-sentence and 15 success lines carry a joined `- **verified:**` sub-bullet (fold `97e0816ad2`); the foundry memlog's last STEWRD-CAP-7 line (2026-09-17) names FR ← CAP in its pre-amendment form; the ledger has no row for atlas STEWRD-CAP-72, doctor STEWRD-CAP-92 or STEWRD-CAP-93
**When** the operator rules on 2026-10-26 that a requirement cites defined capabilities only, and (e) that every minted CAP routes `rebuild`
**Then** no steward capability line reads `from spec-`, no bullet reads 'See absorbed', the 15 verified sub-bullets are their own lines again, the foundry memlog carries the 2026-10-26 STEWRD-CAP-7 event, and the ledger carries the three rows as `rebuild`
**And** 168 capability lines before and after; no id, order, provenance line or status moves; no Epic 44 key moves; `capability-ledger-check`, `chain-completeness`, `chain-currency` (steward) and `detectors-ci` stay green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CAPBLT-CAP-2`, `REGEN-CAP-5`, `STEWRD-CAP-100`, `STEWRD-CAP-101`, `STEWRD-CAP-102`, `STEWRD-CAP-121`, `STEWRD-CAP-122`, `STEWRD-CAP-125`, `STEWRD-CAP-126`, `STEWRD-CAP-134`, `STEWRD-CAP-144`, `STEWRD-CAP-145`, `STEWRD-CAP-165`, `STEWRD-CAP-166`, `STEWRD-CAP-25`, `STEWRD-CAP-36`, `STEWRD-CAP-47`, `STEWRD-CAP-49`, `STEWRD-CAP-50`, `STEWRD-CAP-51`, `STEWRD-CAP-52`, `STEWRD-CAP-67`, `STEWRD-CAP-68`, `STEWRD-CAP-81`, `STEWRD-CAP-82`, `STEWRD-CAP-83`, `STEWRD-CAP-84`, `STEWRD-CAP-85`, `STEWRD-CAP-94`, `STEWRD-CAP-95`, `STEWRD-CAP-97`, `STEWRD-CAP-98` and `STEWRD-CAP-99`. Restored on the evidence of `archive-v6/epics.md` line 7557, the archived Story 111.1's `**FR/AD:**` field: spec-one-chain-per-station CAP-5 (amended 2026-10-26), spec-one-chain-per-station CAP-3 and CAP-7 (the foundry on-ramp); spec-foundry-regen
