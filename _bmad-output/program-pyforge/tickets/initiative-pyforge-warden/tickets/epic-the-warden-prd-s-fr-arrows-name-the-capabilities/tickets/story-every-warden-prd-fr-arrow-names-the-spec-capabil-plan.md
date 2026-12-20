---
title: "19.1: Every warden PRD FR arrow names the Spec capability that realizes it"
type: chore
ticket: 1
created: '2026-10-25'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/prd-pyforge-warden-2026-07-14/prd-pyforge-warden-2026-07-14.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
---

<intent-contract>

## Intent

**Problem:** six of the warden PRD's FR arrows are wrong or missing. Line numbers are at `fd06415e4d`.

- **Where the arrows came from.** The 2026-09-17 fold commit `548e907247` ("land warden fold") gave each requirement
  bullet the capability of its PRD subsection. FR-11 (an offline, air-gapped vulnerability database that records its
  source and snapshot time) and FR-12 (a stale database routes the run to `indeterminate`) sit under the vulnerability
  subsection and read WARDEN-CAP-4, although WARDEN-CAP-11 (air-gapped operation) states both almost word for word. FR33 and FR35
  (the license and currency gate flags) are written without the hyphen (`**FR33 *(v1, flag-activated …)*:**`), so the
  fold's extractor skipped them and they carry no arrow.
- **Why nothing noticed.** Doctor's `fr-without-cap` (`pyforge/doctor/sources/one_chain.py`) checks only that a cited
  CAP exists, and its `FR-\d+` grammar cannot see an unhyphenated id.
- **What found it.** The fleet audit of 2026-10-25, after marshal Story 105.1 (#2314).

**Approach:**
- **The table is the contract.** `spec-pyforge-warden`'s memlog carries the approved table (the 2026-10-25 decision
  entry "the approved table for Story 19.1"): FR-11 ← WARDEN-CAP-11, WARDEN-CAP-4; FR-12 ← WARDEN-CAP-11, WARDEN-CAP-4 (both were WARDEN-CAP-4);
  FR33 ← WARDEN-CAP-5; FR35 ← WARDEN-CAP-5, WARDEN-CAP-11 (both had none); after review, FR-34 and FR-36 ← WARDEN-CAP-4, WARDEN-CAP-11. Evidence: WARDEN-CAP-11's and WARDEN-CAP-5's success text in
  `../../../initiative-pyforge-warden.md`.
- **The rewrite.** FR-11's and FR-12's arrows are replaced. FR33 and FR35 gain `← WARDEN-CAP-5` after the bold id, in FR-32's
  shape (`- **FR33** ← WARDEN-CAP-5 *(v1, flag-activated — D12 2026-07-16)*: …`); their ids keep their spelling, and no word
  of their text changes.

- **The record.** A PRD `## Currency reconciliation — 2026-10-25 (Story 19.1)` section lists the change; the PRD,
  spine and epics `updated:` stamps move with notes.
- **`type: chore`, no flag.** A traceability correction to a planning artifact; under `spec-feature-flag-governance`
  Q1 a chore carries no flag. Planning files only, so it is built in its own chain PR, not dispatched.

Ledger key: `19-1-every-warden-prd-fr-arrow-names-the-spec-capability-that-realizes-it`.
Type / Effort / Deps: chore / XS / —.

### Living CAP citations

- **`spec-one-chain-per-station` CHNSTN-CAP-5** (FRs derive from CAPs): every FR names the capability it derives from; this
  story makes warden's names true.
- **`spec-one-chain-per-station` CHNSTN-CAP-3** (the station fold procedure): the fold this story corrects.
- No `spec-pyforge-warden` CAP is minted, and no `SPEC.md` text changes.
- **Origin.** `docs/dreams/pyforge-warden.md` Realization log, the 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) entry; the operator's ruling of 2026-10-25 "Do rows 1-5 in one PR".

## Acceptance Criteria

- **AC1 — The six arrows.** FR-11, FR-12, FR-34, FR-36, FR33 and FR35 carry exactly their new arrows, and no other FR bullet
  changed (a diff of the PRD's `- **FR` lines against `fd06415e4d` shows exactly 6 changed lines).
- **AC2 — Every cited capability exists.** Each `CAP-n` in a changed arrow without a `spec-` prefix is declared in
  `../../../initiative-pyforge-warden.md`.
- **AC3 — Gates.** `fr-without-cap`, `chain-currency`, `chain-completeness` and `detectors-ci` stay green.

## Boundaries & Constraints

**Always:**
- Change only the arrow text of the lines in the table, and re-stamp what chain currency requires in the same commit.
- Keep FR33 and FR35 spelled without the hyphen; renaming them needs an operator ruling.

**Never:**
- Never change an FR's number, title or body, `SPEC.md`, or a detector.

## I/O & Edge-Case Matrix

| Bullet | Before | After |
|---|---|---|
| FR-10, FR-13 | WARDEN-CAP-4 | unchanged |
| FR-34, FR-36 | WARDEN-CAP-4 | WARDEN-CAP-4, WARDEN-CAP-11 (review) |
| FR-11, FR-12 | WARDEN-CAP-4 | WARDEN-CAP-11, WARDEN-CAP-4 |
| FR33 | no arrow (unhyphenated, skipped by the fold) | WARDEN-CAP-5; spelling kept |
| FR35 | no arrow (unhyphenated, skipped by the fold) | WARDEN-CAP-5, WARDEN-CAP-11 (review); spelling kept |
| every other FR | section-mapped or hand-written, traced | unchanged |

</intent-contract>

## Binding

- Parent capabilities: `spec-one-chain-per-station` CHNSTN-CAP-5 and CHNSTN-CAP-3. No CAP is minted, and no `SPEC.md` text changes.
- Dream: `docs/dreams/pyforge-warden.md` § *Realization log*, the 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) entry.
- Epic: Epic 19 (new), minted with this story. `epic-19` and `epic-19-retrospective` are minted with it.
- Ledger key: `19-1-every-warden-prd-fr-arrow-names-the-spec-capability-that-realizes-it`.
- Deps: —.
- Minted 2026-10-25 in one chain commit; built in the same PR (the five-station FR-arrow PR: herald 46.1, mason 32.1,
  warden 19.1, steward 110.1, marshal 106.1 and 106.2, atlas 40.1).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (the station's `verify_commands`).

**Run before the push (not dispatch gates):**
- `git diff fd06415e4d -- _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/prd-pyforge-warden-2026-07-14/prd-pyforge-warden-2026-07-14.md | grep -c '^+- \*\*FR'` — expected: `6` (AC1).
- `pixi run -e pyforge-guild python -m pyforge.doctor.sources fr-without-cap` — expected: OK.
- `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --json --project pyforge-warden` — expected: no errors.
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0.

## Auto Run Result

Status: done (hand-built and promoted to `done` in the chain PR, as #2240 did; the merge subject names marshal 106.1's key, the others land through their ledgers at `main` reading `done`)
Implementation: the PRD FR arrows rewritten from the memlog table; PRD and spine § Currency reconciliation —
2026-10-25 (Story 19.1) added; PRD, spine and epics re-stamped.

## Spec Change Log

- 2026-10-25: minted from the Dream entry of 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) at the operator's ruling of 2026-10-25 "Do rows 1-5 in one PR". `type: chore`, no flag.
- 2026-10-25: implemented in the chain PR; moved to `in-review`.
- 2026-10-25: round-1 review amendments applied on the operator's ruling "Apply all (Recommended)": FR-34 and FR-36 read
  WARDEN-CAP-4, WARDEN-CAP-11, FR35 reads WARDEN-CAP-5, WARDEN-CAP-11; six bullets.
- 2026-10-25: promoted to `done` in the chain PR after the independent review and its round-1 amendments: this spec, its `epics.md` Status line and its ledger keys.

## Review Triage Log

- **Round 1, 2026-10-25 (an independent reviewer over `fd06415e4d..efc10887a7`, reading the diff against the
  Specs and the pre-fold text): PASS, 0 blockers, 5 should-fix, 9 nits across the seven stories.**
  Warden: FR-11, FR-12, FR33 and FR35 confirmed. Should-fix: FR-36 also needs WARDEN-CAP-11 (cached KEV and EPSS feeds,
  offline by default, snapshot provenance), the evidence class used for FR-11. Nits: FR35 also WARDEN-CAP-11 (its
  freshness precondition), optionally FR-34 also WARDEN-CAP-11; the PRD section should say the bold span moved; the spec's
  effort read S against the epics' XS. All applied on the operator's ruling "Apply all (Recommended)"; six bullets.

## Criteria from v6 epics.md (Story 19.1)

As the operator reading the warden PRD to learn which capability a requirement serves,
I want every FR arrow to name the capability the Spec actually carries,
So that a requirement traces to its contract instead of to the subsection the fold mapped it from.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-5 (FRs derive from CAPs) and CHNSTN-CAP-3 (the station fold procedure) • Dream 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) • operator ruling 2026-10-25
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md` (six FR bullets and a currency-reconciliation section); the spine and epics `updated:` re-stamps
**Spec:** `planning-artifacts/specs/spec-19-1-every-warden-prd-fr-arrow-names-the-spec-capability-that-realizes-it.md`
**Given** `fd06415e4d`, where the fold commit `548e907247` gave FR-11 and FR-12 `← WARDEN-CAP-4` and skipped FR33 and FR35
**When** the story lands
**Then** each of the six bullets carries the arrow in the spec-pyforge-warden memlog's 2026-10-25 table as amended after review, and every cited CAP exists
**And** doctor's `fr-without-cap` and the planning detectors stay green
**Status:** done
