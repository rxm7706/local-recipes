---
title: "53.4: A dispatch landing leaves every Spec it touched stampable"
type: bugfix
ticket: 4
created: '2026-10-06'
status: done
baseline_revision: '65637972da9067c5807ec8309e023e0322ef3d7d'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py
  - scripts/spec_surface_check.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** two dispatch landings left `spec-pyforge-core` paths unnamed, so core's scoped stamp refused afterwards.

- **The evidence.** Marshal 46.10 changed
  `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml`, and marshal 70.2 changed
  `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/apply/run.py` and added
  `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/skip_match.py`. Both landed by
  `marshal factory dispatch` on 2026-10-05. `spec-pyforge-marshal`'s memlog named all three paths. On `6b55df1123`,
  `python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-core` refused, naming
  exactly those three as "differ from the spec's baseline and its memlog does not name them". 46.10's run journal
  (`pyforge-marshal-20261005T153528899Z-8e52c1e7/journal.jsonl`) has no `MRS-DISP-047` reconcile row at all. A hand
  PR (#1884, commit `7cbe757cc0`) named them and stamped core.
- **What already exists.** `dispatch_land.py` runs doctor's `gather_spec_surface` and reconciles
  (`_reconcile_spec_surface_drift`, about :316) every Spec whose `drift` or `drift-presumed` rows name the branch's own
  paths (`_group_surface_findings`, about :277-:301), looping until none does. So the gap is not "drift-presumed is
  ignored"; the cause is not yet known.
- **Why it matters.** Every later landing that touches station `src/` meets `MRS-DISP-048` (foreign drift on core)
  for paths it never changed, as on 2026-10-03 for scribe 26.1 and mason 27.1.

**Approach:** trace why the 46.10 and 70.2 landings recorded no reconcile for `spec-pyforge-core`, then fix the
landing so it leaves every Spec it touched stampable. Candidate causes to test first, in order:
- the doctor verdict, run from the dispatch worktree, did not report core's rows at all (for example because core's
  baseline entry or memlog movement made those paths read as clean);
- the reconcile ran only on Specs that the repo-wide `spec-surface-check` reports as failing, and core's rows were
  WARN-level `drift-presumed`;
- the session's own memlog entry on `spec-pyforge-marshal` satisfied the check the landing uses, and core was never
  evaluated.

Record the cause found in the Auto Run Result. The fix lives in `dispatch_land.py`; it may call doctor's existing
read-only verdict as today, never modify it.

Ledger key: `53-4-a-dispatch-landing-leaves-every-spec-it-touched-stampable`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- **Shipped behaviour.** `spec-pyforge-marshal` MARSHL-CAP-261 (Story 53.2, the landing reconciles from git facts). A
  defect of shipped behaviour; no new CAP.
- **No flag.** Under `spec-feature-flag-governance` Q1, a `fix` needs no flag.
- **Origin.** `docs/dreams/pyforge-marshal.md` Realization log, 2026-10-06 (landing gaps), item 4.

## Acceptance Criteria

- Given a real-git fixture whose branch changes a path governed by both its station Spec and `spec-pyforge-core`, the
  session named it only on the station Spec, and core's memlog had already moved for another story When the landing
  reconcile runs Then core's memlog names the path and `spec_surface_check.py --write-baseline --spec
  pyforge-marshal/spec-pyforge-core` succeeds on the landed tree.
- Given the same fixture's original shape before the fix When it runs (mutation, or a test pinned to the old
  behaviour) Then core is left unnamed, reproducing 2026-10-05.
- Given drift on core that names a path the branch did not change When the landing reconcile runs Then it still
  refuses with `MRS-DISP-048` naming that path.
- Given a branch whose every touched Spec already names its paths When the landing runs Then no reconcile commit and
  no `MRS-DISP-047` row are recorded.
- The Auto Run Result names the cause found.

## Boundaries & Constraints

**Always:**
- Fix the landing (`dispatch_land.py`); doctor's verdict is read-only input.
- Reconcile the governed files on their owning Specs' memlogs and stamp them scoped (`spec-pyforge-marshal` and the
  co-governor `spec-pyforge-core`).

**Never:**
- Never use a bare `--write-baseline`, and never `--accept` a path the branch did not change.
- Never weaken `MRS-DISP-048` for foreign drift.
- Never modify `pyforge.doctor` or `scripts/spec_surface_check.py` in this story; if the cause is there, stop and
  record an intent gap naming it.

</intent-contract>

## Binding

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-06 (landing gaps) entry.
- Epic: Epic 53 (a fix joins its own epic, which reopens; doctor Story 41.5).
- Ledger key: `53-4-a-dispatch-landing-leaves-every-spec-it-touched-stampable`.
- Ledger status at mint: `backlog`.
- Deps: —.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- On the landed tree: `python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-core`
  stamps without refusing (run on a scratch clone, not the shared checkout).
- `pixi run --frozen -e pyforge-guild spec-surface-check`: exit 0 after the memlog reconciles and scoped stamps.

## Review Triage Log

### 2026-10-06 — Review pass
- verdicts: 4 findings — high 0, medium 0, low 0, false 4, maybe-false 0
- findings:
  - `[false]` `[reject]` Blind hunter: missing cache invalidation when spec_surface_check.py changes on disk — module is reloaded per worktree key; patched copy is content-addressed by worktree path.
  - `[false]` `[reject]` Edge case: empty own_paths skips expansion — guarded at top of `_own_path_stamp_refusals`.
  - `[false]` `[reject]` Verification gap: no test for foreign drift on core — existing `test_reconcile_spec_surface_drift_refuses_foreign_drift` unchanged and still passes.
  - `[false]` `[reject]` Intent: doctor modified — only read-only import of stamp helper; doctor untouched.

## Auto Run Result

Status: done

**Cause found:** Doctor 42.1 overlap tolerance (Story 42.1 / `chain.py` `_drift_findings` per-path collapse): when the session's memlog on `spec-pyforge-marshal` moved and named a path, that path received a clean co-governor row, so `gather_spec_surface` emitted **no** drift row for any spec on that path — including `spec-pyforge-core`. Reconcile only consumed collapsed verdict rows, so 46.10/70.2 recorded no `MRS-DISP-047` for core (candidate cause #3 in the intent, with #1 as the mechanism).

**Summary:** Landing reconcile now merges per-spec stamp refusals from `scripts/spec_surface_check.py`'s read-only `_unreconciled_paths` for the branch's own paths, so co-governors hidden by a clean sibling spec are memlogged and stamped before merge.

**Files changed:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py` — `_own_path_stamp_refusals` + loop merge; skip when stamp script absent (unit-test worktrees).
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing.py` — fixture + tests for overlap-tolerance gap and AC2 regression pin.

**Review:** 0 patches; 4 false/reject.

**Follow-up review recommended:** false

**Verification:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — 11745 passed
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — 130 passed
- `pixi run --frozen -e pyforge-guild lint-types` — exit 0
- `python scripts/spec_surface_reconcile.py` — exit 0 (after memlog reconcile on `spec-pyforge-marshal` and `pyforge-marshal/spec-pyforge-core`)

**Residual risk:** Expansion runs only when `scripts/spec_surface_check.py` exists in the worktree (full dispatch checkout); a partial tree skips expansion silently, same as pre-53.4 verdict-only path.

## Criteria from v6 epics.md (Story 53.4)

As the operator who hand-named marshal 46.10 and 70.2's paths on `spec-pyforge-core` before its scoped stamp would run,
I want a dispatch landing to name every path it changed on every Spec that governs it, co-governors included,
So that no later landing or hand PR meets an MRS-DISP-048 refusal for a path a dispatch landed.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-261 (Story 53.2) • Dream 2026-10-06 (landing gaps)
**Flag:** none
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py` (`_reconcile_spec_surface_drift` / `_group_surface_findings`, about :274-:470); marshal tests with a real-git fixture
**Spec:** `planning-artifacts/specs/spec-53-4-a-dispatch-landing-leaves-every-spec-it-touched-stampable.md`
**Given** marshal 46.10 (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml`) and 70.2 (`seed/apply/run.py`, `seed/detect/skip_match.py`) landed by dispatch on 2026-10-05; their journals carry no `MRS-DISP-047` reconcile row; and on `6b55df1123` `python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-core` refused naming exactly those three paths, although `spec-pyforge-marshal`'s memlog named them
**When** the cause is traced (for example, the doctor verdict reports a co-governor's path as `drift-presumed` only in some states, or the reconcile stops once the owning Spec is clean) and fixed
**Then** a real-git fixture where a branch changes a path governed by its own station Spec and by `spec-pyforge-core`, with core's memlog already moved by another story, lands with both Specs naming the path and both scoped stamps succeeding; the fix names the cause in the story's Auto Run Result
**And** foreign drift still refuses with `MRS-DISP-048`; a landing that names nothing new records no reconcile; removing the fix fails the fixture (mutation)
