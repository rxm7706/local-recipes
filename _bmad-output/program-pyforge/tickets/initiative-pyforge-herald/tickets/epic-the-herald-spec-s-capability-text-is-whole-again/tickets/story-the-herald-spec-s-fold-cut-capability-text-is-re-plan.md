---
title: "47.1: The herald Spec's fold-cut capability text is restored"
type: chore
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/prd-pyforge-herald-2026-08-01.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
---

<intent-contract>

## Intent

**Problem:** The 2026-09-17 herald fold (`4251c42229`) rendered 20 capabilities with the placeholder title `from spec-<old>` (their source lines were title-less), wrote 'See absorbed Spec memlog and git history.' into 12 intent/success bullets, and cut 8 bullets at their first source line. A PRD arrow pointing at such a block says nothing, and a title-overlap guard reads nothing.

**Approach:**
- **Memlog first.** A `correction` entry names the fold, the source (`git show 4251c42229^:<absorbed Spec>/SPEC.md`, and the source memlog's `(capability)` entries where the SPEC.md carried none) and the counts; a `decision` entry carries every authored title and bullet for review.
- **Script render.** `restore_caps.py` rejoins each cut bullet to the full source text, restores each placeholder bullet from the source, restores 9 titles from source lines that had one, and takes the 11 authored titles and 4 authored bullets from the decision; the CAP count is asserted unchanged; both `bmad-spec` self-validate passes are logged.
- **Authored text is marked.** Titles authored from intent share a content word with it and duplicate no other herald title; the 3 intents for HERALD-CAP-1..HERALD-CAP-3 (whose pre-fold HER lines carried a title and a *Success:* only) and HERALD-CAP-42's success are written from the title and success text, not invented.
- **No CAP minted.** Herald's PRD arrows were re-traced by Story 46.1; this story changes no PRD requirement.

Ledger key: `47-1-the-herald-spec-s-fold-cut-capability-text-is-restored`.
Type / Effort / Deps: chore / S / —.

### Living CAP citations

- **`spec-one-chain-per-station` CHNSTN-CAP-5** (amended): the capability tier a requirement's arrow must land on, now readable.
- **`spec-one-chain-per-station` CHNSTN-CAP-3**: the fold this story corrects.
- **Origin.** `docs/dreams/pyforge-herald.md` Realization log, the 2026-10-26 entry.

## Acceptance Criteria

- **AC1 — No placeholder.** `grep -c ' — from spec-' SPEC.md` is 0 and `grep -c 'ee absorbed Spec memlog' SPEC.md` is 0 (both were 20 and 12).
- **AC2 — Counts.** 61 `- **CAP-` lines before and after; the restore report (memlog) reads 9 titles restored, 11 authored, 8 placeholder bullets restored, 4 authored, 8 bullets rejoined.
- **AC3 — Fidelity.** Each restored bullet equals the pre-fold source text modulo line wrapping; each authored title shares a content word with its intent; the independent review reads every authored line.
- **AC4 — Gates.** `chain-completeness`, `chain-currency` (herald), `capability-ledger-check` and `detectors-ci` are green.

## Boundaries & Constraints

**Always:**
- Memlog decision before the render; the script asserts the CAP count; re-stamp PRD, spine and epics in the same commit.

**Never:**
- Never hand-edit `SPEC.md`; never renumber, add or remove a CAP; never change a PRD requirement.

## I/O & Edge-Case Matrix

| Block | Before | After |
|---|---|---|
| HERALD-CAP-14..HERALD-CAP-28, HERALD-CAP-43..HERALD-CAP-47 (20) | `from spec-…` titles | 9 source titles, 11 authored |
| HERALD-CAP-1..HERALD-CAP-3, HERALD-CAP-37..HERALD-CAP-42 bullets (12) | 'See absorbed Spec memlog' | source text (8), authored (4) |
| 8 cut bullets | first source line | full source text |

</intent-contract>

## Binding

- Parent capabilities: `spec-one-chain-per-station` CHNSTN-CAP-5 (amended) and CHNSTN-CAP-3. No herald CAP is minted.
- Dream: `docs/dreams/pyforge-herald.md` § *Realization log*, the 2026-10-26 entry.
- Epic: Epic 47 (new), minted with this story. `epic-47` and `epic-47-retrospective` are minted with it.
- Ledger key: `47-1-the-herald-spec-s-fold-cut-capability-text-is-restored`.
- Deps: —.
- Minted 2026-10-26 in one chain commit; built in the same PR (the one-PR "every requirement derives from a capability" effort: atlas 41.1, doctor 50.1, herald 47.1, marshal 108.1, mason 33.1, scribe 27.1, steward 111.1, warden 20.1).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — expected: pass (this story touches no herald code).

**Run before the push (not dispatch gates):**
- `grep -c ' — from spec-' _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md` — expected: `0` (AC1).
- `grep -c '^- \*\*CAP-' _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md` — expected: `61` (AC2).
- `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --json --project pyforge-herald` — expected: no errors (AC4).
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0 (AC4).

## Auto Run Result

Status: done (hand-built in the chain PR; promoted after the independent reviews, inside the PR)
Implementation: `restore_caps.py` over `4251c42229^` (memlog correction entries, the authored-text decision, self-validate passes 1 and 2 logged); PRD, spine and epics re-stamped with § Currency reconciliation — 2026-10-26 (Story 47.1).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 (every requirement derives from a capability) at the operator's rulings of 2026-10-26 ("yes forbid it"; the ruling sheet accepted in full).

- 2026-10-26: promoted to `done` inside the chain PR after the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR.

## Review Triage Log

- 2026-10-26: the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR; no blocker open at promotion.

## Criteria from v6 epics.md (Story 47.1)

As a reader who opens a herald capability to learn what it guarantees,
I want every capability block in `../../../initiative-pyforge-herald.md` to carry a real title and the full intent and success the 2026-09-17 fold cut or replaced with a placeholder,
So that a PRD arrow's target says what it realizes, and the detector's title-overlap guard reads real titles.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5 (amended 2026-10-26) and CHNSTN-CAP-3 (the station fold procedure); spec-pyforge-herald HERALD-CAP-1..HERALD-CAP-47 (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/SPEC.md` (20 placeholder titles `from spec-…` replaced — 9 restored from the pre-fold source line, 11 authored from the capability's intent; 8 intent/success bullets reading 'See absorbed Spec memlog' restored from the source, 3 intents and 1 success authored where the source carried none; 8 cut bullets rejoined — by script from `git show 4251c42229^`, every id, order and provenance line stable); `.memlog.md` (the correction and decision entries carrying the authored text); PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-47-1-the-herald-spec-s-fold-cut-capability-text-is-restored.md`
**Given** at `92fa3edbbd` 20 herald CAP titles read `from spec-<old>` (the source line was a title-less `**CAP-k**`), 12 bullets read 'See absorbed Spec memlog and git history.' and 8 bullets end mid-sentence (fold `4251c42229`)
**When** the restore script rejoins each cut bullet to its pre-fold source text, restores each placeholder from the source block or the source memlog's capability entry, and takes the authored titles and bullets the memlog decision of 2026-10-26 carries where the source has none
**Then** no capability line reads `from spec-`, no bullet reads 'See absorbed', every intent and success is the source's full text or the recorded authored text, and the independent review reads every authored title and bullet
**And** 61 capability lines before and after; no id, order, provenance line or status moves; `chain-completeness`, `chain-currency` (herald) and `detectors-ci` stay green
**Status:** done
