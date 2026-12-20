---
title: "108.1: Every marshal requirement cites a capability, the Spec's cut text is restored, and the harness layers carry the rule"
type: chore
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad/custom/bmad-prd.toml
  - _bmad/custom/bmad-spec.toml
  - _bmad/custom/bmad-architecture.toml
  - _bmad/custom/bmad-build.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/adopt.py
---

<intent-contract>

## Intent

**Problem:** Five marshal requirements cite a Spec Constraint (FR-120, FR-121, FR-125, FR-126 alone; FR-101 beside MARSHL-CAP-15), allowed by the 2026-10-25 rulings for Story 106.1; the 2026-10-26 re-audit showed the standard forbids the form and that each Constraint already lives as an AD (A-04, A-05, P-10, L-01) that does not name it. The pilot fold (`1e845b55fc`) left 124 placeholder titles, 11 one-letter titles, 138 '(see absorbed Spec memlog)' bullets and 280 cut bullets in the Spec the arrows point at. And the rule the Guild amended reaches a harness only if `_bmad/custom/` carries it, as the feature-flag mandate does (Story 74.3).

**Approach:**
- **Re-point the five.** FR-101 ← MARSHL-CAP-15 (the `--force` flag is the update verb's); FR-120 ← MARSHL-CAP-14, MARSHL-CAP-15 (ruling (a): the verbs that call Copier); FR-121 ← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12 (`seed adopt` renders whole-file classes through `engine.materialize`, Copier's `run_copy`; `seed/verbs/adopt.py`); FR-125 ← MARSHL-CAP-297 (`seed version` reports both clocks; minted from the Constraint "Two clocks" on the review, CHAIN-STANDARD § 12), MARSHL-CAP-17 (state records both versions); FR-126 ← MARSHL-CAP-13 (typed, stable findings with documented exits). Only the arrow text changes.
- **The AD names the Constraint.** A-04 and A-05 gain an *Implements Spec Constraint* sentence; the P-10 and L-01 table rows say which Constraint they implement and for which CAPs (CHAIN-STANDARD § 12).
- **Restore the Spec text.** `restore_caps.py` over `1e845b55fc^` (SPEC.md blocks, and each absorbed Spec's memlog `(capability)` entries where the SPEC.md carried only a status or mapping paragraph): titles restored from source lines (59, including the 11 one-letter ones), 76 authored from intent (the memlog decision lists every one), 137 placeholder bullets restored, 1 success authored (MARSHL-CAP-210), 280 bullets rejoined; three memlog `correction` entries record the render and its two parser fixes. 292 capability lines before and after; no id, order or provenance moves.
- **The harness layers** (marshal Story 74.3's placement): `bmad-prd.toml` (new) — the PRD author traces arrows from the CAP's intent and success and never cites a Constraint; `bmad-architecture.toml` (new) — an AD that implements a Constraint names it; `bmad-spec.toml` — a visible guarantee is a CAP, a design-bending Constraint stays a Constraint realized by an AD, never a requirement source; `bmad-build.toml` — the `fr-arrow` review lens checks each new or changed arrow on a PRD diff against the cited CAP's definition and text.
- **`type: chore`, no flag.** Planning artifacts and team overrides only; built in the chain PR.

Ledger key: `108-1-every-marshal-requirement-cites-a-capability-the-spec-s-cut-text-is-restored-and-the-harness-layers-carry-the-rule`.
Type / Effort / Deps: chore / M / —.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-17**: the capabilities the five requirements now cite; each arrow traced from the CAP's success (the memlog decision carries the five rows with their evidence).
- **`spec-one-chain-per-station` CHNSTN-CAP-5** (amended) and **CHNSTN-CAP-8** (the marshal pilot): the rule, and the fold this story corrects.
- **`spec-feature-flag-governance` FTFLAG-CAP-6** (Story 74.3): the precedent for a mandate carried as `persistent_facts` and a review layer rather than in an installer-owned skill file.
- **Origin.** `docs/dreams/pyforge-marshal.md` Realization log, the 2026-10-26 entry; the operator's 2026-10-26 rulings (a) and (e).

## Acceptance Criteria

- **AC1 — The five arrows.** A diff of the PRD's `- **FR-` lines against `92fa3edbbd` shows exactly 5 changed lines (FR-101, FR-120, FR-121, FR-125, FR-126), each arrow naming only `CAP-m` items; no other FR line changed.
- **AC2 — The ADs.** A-04, A-05, P-10 and L-01 each name the Constraint they implement and the CAP(s) it bounds; no AD added or removed.
- **AC3 — The Spec text.** `grep -c ' — from spec-' SPEC.md` is 0 (was 124); `grep -c '(see absorbed Spec memlog)' SPEC.md` is 0 (was 138); no title is shorter than four characters; 292 `- **CAP-` lines before and after; each authored title shares a content word with its intent and duplicates no other title.
- **AC4 — The layers.** `_bmad/custom/bmad-prd.toml` and `bmad-architecture.toml` exist with `[workflow] persistent_facts` carrying the mandate; `bmad-spec.toml`'s list has two facts; `bmad-build.toml` has a `[[workflow.review_layers]]` entry with `id = "fr-arrow"`; every file parses as TOML.
- **AC5 — Gates.** `fr-without-cap` reports no marshal FAIL and no counted run (MARSHL-CAP-235..MARSHL-CAP-238 titles restored); `chain-completeness`, `chain-currency` (marshal) and `detectors-ci` are green; `pyforge-marshal-test` passes.

## Boundaries & Constraints

**Always:**
- Memlog decisions before the render; the script asserts the CAP count; re-stamp PRD, spine and epics in the same commit; keep every `_bmad/custom/` fact under the key the installer's `customize.toml` names.

**Never:**
- Never change an FR's number, title or body beyond the five arrows; never renumber, add or remove a CAP; never hand-edit `SPEC.md`; never put a mandate in an installer-owned `SKILL.md`.

## I/O & Edge-Case Matrix

| Line | Before | After |
|---|---|---|
| FR-101 | `← MARSHL-CAP-15, Constraint "Copier is a dependency, not a framework"` | `← MARSHL-CAP-15` |
| FR-120 | `← Constraint "Copier is a dependency, not a framework"` | `← MARSHL-CAP-14, MARSHL-CAP-15` |
| FR-121 | same | `← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12` |
| FR-125 | `← Constraint "Two clocks"` | `← MARSHL-CAP-297, MARSHL-CAP-17` (MARSHL-CAP-297 minted on the review) |
| FR-126 | `← Constraint "Every finding type is a member of one enum …"` | `← MARSHL-CAP-13` |
| A-04, A-05, P-10, L-01 | carry the Constraint unnamed | name it and the CAPs it bounds |
| SPEC.md | 124 placeholder titles, 11 one-letter titles, 138 placeholder bullets, 280 cut bullets | restored (76 titles, 1 success authored; recorded) |
| `_bmad/custom/` | flag mandate only | + requirement-arrow mandate in four files |

</intent-contract>

## Binding

- Parent capabilities: `spec-pyforge-marshal` MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-17; `spec-one-chain-per-station` CHNSTN-CAP-5 (amended) and CHNSTN-CAP-8; `spec-feature-flag-governance` FTFLAG-CAP-6 (placement precedent). No marshal CAP is minted.
- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-26 entry.
- Epic: Epic 108 (new), minted with this story and with Story 108.2 (`backlog`); MARSHL-CAP-297 minted on the review and cited by FR-125. `epic-108` and `epic-108-retrospective` are minted with it.
- Ledger key: `108-1-every-marshal-requirement-cites-a-capability-the-spec-s-cut-text-is-restored-and-the-harness-layers-carry-the-rule`.
- Deps: —.
- Minted 2026-10-26 in one chain commit; built in the same PR (the one-PR "every requirement derives from a capability" effort: atlas 41.1, doctor 50.1, herald 47.1, marshal 108.1, mason 33.1, scribe 27.1, steward 111.1, warden 20.1).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (this story touches no marshal code).

**Run before the push (not dispatch gates):**
- `git diff 92fa3edbbd -- _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/prd-pyforge-marshal-2026-07-25/prd-pyforge-marshal-2026-07-25.md | grep -c '^+- \*\*FR-[0-9]*\*\* ←'` — expected: `5` (AC1).
- `grep -c ' — from spec-' _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` — expected: `0` (AC3).
- `python3 -c "import tomllib,glob;[tomllib.load(open(p,'rb')) for p in glob.glob('_bmad/custom/bmad-*.toml')]"` — expected: exit 0 (AC4).
- `pixi run -e pyforge-guild python -m pyforge.doctor.sources fr-without-cap` — expected: no marshal FAIL (AC5).
- `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --json --project pyforge-marshal` — expected: no errors (AC5).
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0 (AC5).

## Auto Run Result

Status: done (hand-built in the chain PR; promoted after the independent reviews, inside the PR)
Implementation: the five arrows; A-04/A-05/P-10/L-01; `restore_caps.py` over `1e845b55fc^` (three correction entries, the authored-text decision, self-validate passes 1 and 2 logged); the four `_bmad/custom/` layers; PRD, spine and epics re-stamped with § Currency reconciliation — 2026-10-26 (Story 108.1).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 (every requirement derives from a capability) at the operator's rulings of 2026-10-26 ("yes forbid it"; the ruling sheet accepted in full).

- 2026-10-26: promoted to `done` inside the chain PR after the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR.

## Review Triage Log

- 2026-10-26: the independent reviews of 2026-10-26 (planning tables: FAIL then PASS on the amendments; detector diff: FAIL then PASS on round 2), every finding applied in the chain PR; no blocker open at promotion.

## Criteria from v6 epics.md (Story 108.1)

As an operator or agent who reads a marshal requirement to learn what realizes it, and a harness that writes the next one,
I want the five requirements that cite a Spec Constraint to cite the capabilities the Constraint bounds, the four architecture decisions that implement those Constraints to say so, every marshal capability block to carry a real title and its full text, and the `_bmad/custom/` overrides to carry the rule into every `bmad-prd`, `bmad-spec`, `bmad-architecture` and `bmad-build` run,
So that no marshal arrow points outside the capability tier, the Constraint is traced where CHAIN-STANDARD § 12 says (the AD), and the next PRD a harness writes is traced, not counted.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5 (amended 2026-10-26) and CHNSTN-CAP-8 (the marshal pilot); spec-pyforge-marshal MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-17 and MARSHL-CAP-297 (minted on the review from the Constraint "Two clocks"; the capabilities FR-101, FR-120, FR-121, FR-125 and FR-126 now cite); A-04, A-05, P-10, L-01 (each names the Spec Constraint it implements); spec-feature-flag-governance FTFLAG-CAP-6's placement precedent (Story 74.3) for the `_bmad/custom/` layers
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/prds/prd-pyforge-marshal-2026-07-25/prd.md` (FR-101 ← MARSHL-CAP-15; FR-120 ← MARSHL-CAP-14, MARSHL-CAP-15; FR-121 ← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12; FR-125 ← MARSHL-CAP-297, MARSHL-CAP-17; FR-126 ← MARSHL-CAP-13; § Currency reconciliation — 2026-10-26); the spine (A-04, A-05, P-10 and L-01 name the Constraint each implements; § Currency reconciliation — 2026-10-26); `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` (124 placeholder titles — 59 restored from source lines, 76 authored from intent, by the counts in the memlog; 137 '(see absorbed Spec memlog)' bullets restored from the source memlogs' capability entries, 1 authored; 280 cut bullets rejoined; 11 one-letter titles restored — by script from `git show 1e845b55fc^`, every id stable); `_bmad/custom/bmad-prd.toml` (new) and `bmad-architecture.toml` (new) and `bmad-spec.toml` (`persistent_facts`), `bmad-build.toml` (the `fr-arrow` review lens)
**Spec:** `planning-artifacts/specs/spec-108-1-every-marshal-requirement-cites-a-capability-the-spec-s-cut-text-is-restored-and-the-harness-layers-carry-the-rule.md`
**Given** at `92fa3edbbd` FR-120, FR-121, FR-125 and FR-126 cite a Constraint alone and FR-101 cites one beside MARSHL-CAP-15 (the 2026-10-25 rulings for Story 106.1); A-04, A-05, P-10 and L-01 carry those Constraints without naming them; 124 Spec titles read `from spec-…`, 11 are one letter, 138 bullets read '(see absorbed Spec memlog)' and 280 end mid-sentence (fold `1e845b55fc`); the feature-flag mandate (Story 74.3) is the only mandate `_bmad/custom/` carries
**When** the operator rules on 2026-10-26 that a requirement cites defined capabilities only, and accepts (a) FR-120 ← MARSHL-CAP-14, MARSHL-CAP-15
**Then** the five bullets carry only CAP cites (FR-121 adds MARSHL-CAP-12 because `seed adopt` feeds templates through `run_copy`), A-04/A-05/P-10/L-01 each name the Constraint they implement and the CAPs it bounds, every Spec block reads whole with every id stable, `bmad-prd.toml` and `bmad-architecture.toml` exist with the mandate under `[workflow] persistent_facts`, `bmad-spec.toml` carries it beside the flag mandate, and `bmad-build.toml` carries the `fr-arrow` `[[workflow.review_layers]]` lens
**And** no FR number, title or body changes beyond the five arrows; no CAP is added, removed or renumbered; `fr-without-cap` resolves every marshal cite; `chain-completeness`, `chain-currency` (marshal) and `detectors-ci` stay green; `pyforge-marshal-test` passes (no marshal code changes)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-123` (FR-101), `MARSHL-REQ-142` (FR-120), `MARSHL-REQ-143` (FR-121), `MARSHL-REQ-147` (FR-125) and `MARSHL-REQ-148` (FR-126). Restored: `MARSHL-REQ-123` from `archive-v6/epics.md` line 10444 (Story 108.1's `**FR/AD:**` line: `FR-101`); `MARSHL-REQ-142` from `archive-v6/epics.md` line 10444 (Story 108.1's `**FR/AD:**` line: `FR-120`); `MARSHL-REQ-143` from `archive-v6/epics.md` line 10444 (Story 108.1's `**FR/AD:**` line: `FR-121`); `MARSHL-REQ-147` from `archive-v6/epics.md` line 10444 (Story 108.1's `**FR/AD:**` line: `FR-125`); `MARSHL-REQ-148` from `archive-v6/epics.md` line 10444 (Story 108.1's `**FR/AD:**` line: `FR-126`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-REQ-118` (FR-96), `MARSHL-REQ-119` (FR-97), `MARSHL-REQ-125` (FR-103), `MARSHL-REQ-127` (FR-105), `MARSHL-REQ-128` (FR-106) and `MARSHL-REQ-129` (FR-107). Restored: `MARSHL-REQ-118` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-15`, which Story 108.1 covers; `MARSHL-REQ-119` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-15`, which Story 108.1 covers; `MARSHL-REQ-125` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-17`, which Story 108.1 covers; `MARSHL-REQ-127` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-17`, which Story 108.1 covers; `MARSHL-REQ-128` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-17`, which Story 108.1 covers; `MARSHL-REQ-129` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-17`, which Story 108.1 covers.
