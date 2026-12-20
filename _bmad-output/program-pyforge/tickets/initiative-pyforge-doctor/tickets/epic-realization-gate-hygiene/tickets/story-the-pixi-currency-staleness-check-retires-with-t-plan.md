---
title: "21.17: The pixi-currency staleness check retires with the campaigns it watched"
type: chore
ticket: 17
created: '2026-12-06'
status: done
difficulty: 'easy'
story: 21-17-the-pixi-currency-staleness-check-retires-with-the-campaigns-it-watched
spec: spec-pyforge-doctor
surface:
  - docs/dreams/pyforge-doctor.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/.memlog.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/SPEC.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/prds/prd-pyforge-doctor-2026-07-25/prd.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/architecture/architecture-pyforge-doctor-2026-07-25/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/sprint-status-ledger.yaml
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/test-architecture.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pixi_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_pixi_currency.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_models.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_unmeasured.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py
  - src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py
  - scripts/detectors.py
  - tests/scripts/test_detectors_doctor_sources.py
  - pixi.toml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py
  - src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/.memlog.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-python-foundry-cutover/launch-slice.md
  - docs/how-to/pixi-tasks.md
  - docs/reference/detectors.md
  - docs/map.yaml
  - docs/foundry/capability-ledger.yaml
  - tests/durations/pyforge-doctor-live.json
  - .claude/skills/pyforge-doctor/0.1.8/pyforge-doctor/SKILL.md
  - .claude/skills/pyforge-doctor/0.1.8/pyforge-doctor/metadata.json
  - .claude/skills/pyforge-doctor/0.1.8/pyforge-doctor/provenance-map.json
  - .claude/skills/pyforge-doctor/skill-brief.yaml
  - docs/how-to/diagnose-with-doctor.md
  - docs/reference/roadmap.md
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md
  - presentations/pyforge-doctor/**
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/.memlog.md
  - scripts/.spec-surface-baseline.json
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-21-17-the-pixi-currency-staleness-check-retires-with-the-campaigns-it-watched.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - archive/docs/dreams/pixi-candidate-currency.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-realization-gate-hygiene/tickets/story-the-pixi-candidate-ledgers-get-their-staleness-c-plan.md
  - docs/governance/pin-policy.yaml
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `pixi run -e pyforge-guild detectors-ci` exits 0 and has printed, for months:

```
✔ pixi-currency-ledger   pass         0.6s  [pixi-currency-ledger] pixi-currency-ledger-stale: warn -- external-tracking-ledger is 327 pixi.toml commit(s) behind (threshold 30; last ledger touch 2026-08-30 23:13:49 -0500)
```

The source, `sources/pixi_currency.py` (DOCTOR-CAP-69, Story 21.7), finds the last commit that touched each of four ledger
sections of `archive/docs/dreams/pixi-candidate-currency.md` and counts the `pixi.toml` commits since; more than 30 is
a WARN. All four are stale (measured 2026-12-06 with the source's own `git log -L` and `git rev-list --count`):

| Ledger section | Last touch | `pixi.toml` commits since |
|---|---|---|
| The full candidate ledger | 2026-08-30 (`48ddb34b22`) | 329 |
| The version currency ledger | 2026-08-30 (`7bbf13d941`) | 327 |
| The channel-sourcing debt ledger | 2026-09-06 (`f20c54941c`) | 300 |
| The external-tracking gap ledger | 2026-08-30 (`047948e69c`) | 327 |

Nothing writes those sections. The Dream is `status: archived` (folded into `docs/dreams/pyforge-doctor.md` on
2026-10-26), and the four capabilities the ledgers served, DOCTOR-CAP-66, DOCTOR-CAP-67, DOCTOR-CAP-68 and DOCTOR-CAP-70, were retired on
2026-11-10 as closed one-time campaigns. The warning can clear only by a hand edit of an archive file, and would return
in about nine days at the current rate. Held and capped pins are guarded live by steward's
`docs/governance/pin-policy.yaml` and `pin-policy-check` (`spec-pyforge-steward:STEWRD-CAP-167`).

**Ruling:** asked whether to refresh the ledgers, re-home them or retire the check, the operator answered "Yes,
retire it" (2026-12-06).

**Approach:** remove the check whole, in one change.

- Delete `sources/pixi_currency.py` and `tests/unit/test_sources_pixi_currency.py`.
- Remove the `Source.PIXI_CURRENCY_LEDGER` member, its `REGISTRY` row, its `DISPATCH` entry and import, and its value
  in `data/report-schema.json`'s `source` enum (`test_schema_source_enum_matches_the_source_taxonomy_exactly` holds the
  two equal). No stored report is validated against the schema: `__main__._report_schema` validates the report being
  emitted.
- Remove its name from the doctor tests that list every source (taxonomy, dispatch, registry call counts,
  unmeasured, source independence) and the two comments that cited the deleted test file.
- Remove its `scripts/detectors.py` row and its pixi task; the ordering test that placed `general-docs-consistency`
  after it now places it after `frozen-path-changed`, its new neighbour, and asserts the retired name is absent.
- Steward's `estate reconcile` ran it as its one warn-only check: `WARN_CHECKS` becomes empty, the mechanism stays,
  and the test that asserted its name now runs the warn path with a stand-in check.
- Remove the contract's three rows (Sources, Check codes, Inputs); regenerate `docs/how-to/pixi-tasks.md` and
  `docs/reference/detectors.md`; drop the two durations keys of tests that no longer exist; set DOCTOR-CAP-69's
  capability-ledger row to `mode: retire`.
- Retire DOCTOR-CAP-69 in the Spec through a memlog decision and an anchored render, with the operator's approval of the
  render; re-stamp the PRD, spine and epics with § Currency reconciliation — 2026-12-06.

Ledger key: `21-17-the-pixi-currency-staleness-check-retires-with-the-campaigns-it-watched`. Type / Effort / Deps:
chore / S / none.

### Living CAP citations

- `spec-pyforge-doctor` DOCTOR-CAP-69, retired 2026-12-06 by this story; no FR cites it; no AD moves.
- No flag: under `spec-feature-flag-governance` Q1 a `chore` needs none.

## Boundaries & Constraints

**Always:**
- Remove every live wire to the source in the same change, so no reader names a source that does not exist.
- Leave the record: `archive/docs/dreams/pixi-candidate-currency.md`, Story 21.7 and its story spec, the dated
  counts in the spine, the steward estate-refresh journals under `.steward/estate-refresh/`, and the Dreams' dated
  prose stay as written.

**Never:**
- Never weaken another detector, threshold or test; never silence the warning by any means other than removing the
  check.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

</intent-contract>

## Acceptance Criteria

- **AC1 — The warning is gone.** `pixi run -e pyforge-guild detectors-ci` exits 0, read from its exit code, and its
  report has no `pixi-currency-ledger` row.
- **AC2 — Nothing names the source.** `git grep -n "pixi_currency\|PIXI_CURRENCY\|pixi-currency-ledger\|pixi-currency-staleness"`
  over `src/`, `scripts/`, `tests/` and `pixi.toml` finds four lines: the comment in `estate_reconcile.py`, and the
  docstring and two retirement assertions of `test_doctor_source_tasks_include_general_docs_beside_frozen_path`.
- **AC3 — The suites hold.** The doctor and steward station suites, both halves each, and `tests/scripts` exit 0; the
  doctor public-contract meta-test passes with the contract's three rows gone.
- **AC4 — The new assertion fails without the fix.** With the `scripts/detectors.py` row restored,
  `test_doctor_source_tasks_include_general_docs_beside_frozen_path` fails on `"pixi-currency-ledger" not in names`.

## Binding

- Dream: `docs/dreams/pyforge-doctor.md`, the entry of 2026-12-06, "the pixi-currency staleness check retires with the
  campaigns it watched", and the addendum of the same date in the folded pixi-candidate-currency section.
- Epic: Epic 21 (done), the epic of Story 21.7; the story joins it under the operator's ruling of 2026-10-04 on
  fix-forward stories.

## Verification

**Commands:**
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0, no `pixi-currency-ledger` row.
- `pixi run -e pyforge-doctor pyforge-doctor-test` and `pixi run -e pyforge-doctor pyforge-doctor-live-test` -- expected: exit 0.
- `pixi run -e pyforge-steward pyforge-steward-test` and `pixi run -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` -- expected: exit 0.

## Spec Change Log

- 2026-12-06: minted from the station Dream's entry of the same date and the operator's ruling "Yes, retire it".
- 2026-12-06: AC4 shown red first: with `scripts/detectors.py` restored from `HEAD`, the new test failed on
  `assert "pixi-currency-ledger" not in names`; with the row removed it passes.
- 2026-12-06: `environment.yaml` checked, not changed: `pixi project export conda-environment -e build` is
  byte-identical to the tracked file, since only a task left `pixi.toml`.
- 2026-12-06: an independent review of `84e6a1d438` returned FAIL; its findings and the fixes are below, in the
  commit after it.
- 2026-12-06: done.
- 2026-12-06: a second independent review of `e1bcc54eb8` and `aa2cd14b78` returned FAIL on one false count (AC2's grep
  finds four lines, not three) and noted the deck deferral had no tracking row. The full preflight of `4ab0787f77`
  failed on the deck (herald's `test_deck_history.py`), so the deck is re-derived in this change instead of deferred;
  AC2 is corrected.

## Review findings (round 1, 2026-12-06)

An independent reviewer read `84e6a1d438`, ran the suites and returned FAIL. Each finding was re-measured before it was
fixed.

- Blocker, fixed. Removing four lines from `models.py` and five from `sources/__main__.py` moved six exports the doctor
  skill cites by line, so `test_skf_domain_skill.py` failed twice in `pyforge-doctor-live-test`. The skill is
  re-anchored in place at 0.1.8, as doctor Story 78.3 did on 2026-12-02: every `[SRC]`/`[AST]` citation into the two
  files follows its line, `provenance-map.json` and `metadata.json` name the source at `84e6a1d438`, and `SKILL.md`
  and `skill-brief.yaml` carry a dated re-anchor note.
- Blocker, fixed. `docs/how-to/diagnose-with-doctor.md` lists the contract as a source, so the contract's change made
  the page `docs-currency-authored-stale` and `detectors-ci` exited 1 once the change was committed (a run on the
  uncommitted tree had passed). The page was re-read against the contract: it names no source by count and not this
  one, so nothing on it became false; `verified:` moves to 2026-12-06.
- Major, first left for herald's next refresh run, then fixed in this change. The doctor Infographic Deck and poster
  listed `pixi-currency-ledger` under DOCTOR-CAP-69, so herald's deck check reported two `retired-cap` findings. The full
  preflight then failed on it: `pyforge-herald-live-test`'s
  `test_deck_history.py::test_the_surface_group_states_the_present[pyforge-doctor]` (1 failed, 860 passed). So the
  deck is re-derived here by the refresh run's steps 2 and 3 (`docs/how-to/presentation-deck.md`): the flagged row is
  rewritten in the poster source (the source name, its description clause and `DOCTOR-CAP-69` leave the row), then
  `pixi run -e pyforge-herald herald deck sync-all --slug pyforge-doctor` reported `overrode, derived, exported`: the
  facts ledger and its marked literals move to the present (BMAD core 6.12.4, CFE 8.108.0, the story counts), and the
  Infographic Deck, the exports and their input-hash stamps are re-derived. `scripts/deck_currency.py --deck
  pyforge-doctor` then reads `current`, 0 findings. Step 1, the hand merge of edits made to the published poster
  artifact, is the operator's and is not done here; nothing in this change overwrites that artifact.
- Major, fixed. `DW-doctor-56-4-1` (open) names the pixi-currency WARN among its four gaps and the deleted module in
  its location. A `verified:` line records that this gap left with its source and three remain; the location line is
  left as written, since the intake hash covers it.
- Minor, fixed by the two-commit rule. Three generated pages carried a `-dirty` stamp; the last commit re-stamps them
  on a clean tree.
- Minor, fixed. AC2's pathspec did not cover `tests/scripts`; it now names `tests/`. DOCTOR-CAP-69's success line says the
  sweep runs no `pixi-currency-staleness-check`, and the cited test now asserts the task name absent as well as the
  source name.
- Minor, fixed (it predates this story). No test showed that a failing warn-only check alone leaves the reconcile
  green: `test_a_failing_warn_check_alone_leaves_the_reconcile_green` does, with a stand-in check.

## Criteria from v6 epics.md (Story 21.17)

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-69 (retired 2026-12-06); no FR cites it; no AD moves
**Flag:** none (a retirement chore, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/pixi_currency.py` and `tests/unit/test_sources_pixi_currency.py` (removed), the `Source` member in `models.py`, its rows in `sources/__init__.py` and `sources/__main__.py`, `data/report-schema.json`, the doctor tests that list sources, `scripts/detectors.py`, `tests/scripts/test_detectors_doctor_sources.py`, `pixi.toml` (the task), steward's `estate_reconcile.py` and its test, the contract's three rows, `docs/how-to/pixi-tasks.md`, `docs/reference/detectors.md`, `docs/foundry/capability-ledger.yaml`, `tests/durations/pyforge-doctor-live.json`
**Spec:** `planning-artifacts/specs/spec-21-17-the-pixi-currency-staleness-check-retires-with-the-campaigns-it-watched.md`
**Given** `detectors-ci` warns `pixi-currency-ledger-stale` on four ledger sections of `archive/docs/dreams/pixi-candidate-currency.md` that are 300 to 329 `pixi.toml` commits behind, and nothing writes them, since the campaigns they served (DOCTOR-CAP-66 to DOCTOR-CAP-68, DOCTOR-CAP-70) were retired on 2026-11-10 **When** the source, its `Source` member, registry row, dispatcher entry, schema value, detectors row, pixi task and unit tests are removed on the operator's ruling of 2026-12-06 ("Yes, retire it") **Then** `detectors-ci` and steward's `estate reconcile` run no `pixi-currency-staleness-check`, and the warning is gone
**And** no other detector, threshold or test is weakened, steward's warn-only check mechanism stays (with no member), and the archived Dream and Story 21.7's story spec stay as the record
**Status:** done
