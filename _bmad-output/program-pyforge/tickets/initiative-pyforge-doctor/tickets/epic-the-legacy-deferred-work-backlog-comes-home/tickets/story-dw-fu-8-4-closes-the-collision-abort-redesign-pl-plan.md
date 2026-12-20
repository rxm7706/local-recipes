---
title: "Story 8.6: DW-FU-8-4 closes — the collision-abort redesign, plus the parsing gap it surfaced"
type: chore
ticket: 6
created: "2026-08-28"
status: done
recovery_tier: 3
recovery_source: "epics.md"
recovery_date: "2026-09-18"
---

<!-- MINTED 2026-09-18 from epics.md Intent + ACs (Story 8.6). No Tier-3 draft was
     present under planning-artifacts/specs/ as spec-<ledger-key>.md. -->

## Intent

Close `DW-FU-8-4`: once a project promotes once, the whole-batch-abort guard fires forever
on the old, already-promoted orphan's own now-expected re-collision, permanently blocking
any genuinely new orphan added later. Completes the real fleet-wide `--fix` run Epic 8's
closing note left out of scope. Live-confirmed against all 8 fleet projects at Story 8.4's
landing — every one would abort outright if `--fix` were run unscoped.

A second, independent parsing bug surfaces on the same real run: `_consume_bulleted_field_block`
truncates a header-owned entry whose fields are every one its own dashed bullet (no indented
continuation lines) at the second bullet, because any `_BULLET_START_RE` match is treated as
a block-ending sibling — even one whose own key is a recognized field of the same entry
(doctor's `DW-FU-12-4/5/5-2`, steward's `DW-FU-11-4`).

**FR/AD:** FR-15 (`spec-deferred-work-visibility`, DOCTOR-CAP-46)
**Deps:** S-8.4, S-8.5
**Surface:** `scripts/deferred_work_promote.py` (`_BatchValidation`, `_validate_batch`,
`_promote_project`), `pyforge-doctor` `sources/chain.py` (`_consume_bulleted_field_block`),
`tests/scripts/test_deferred_work_promote.py`, `tests/unit/test_sources_chain_deferred_work.py`

## Acceptance Criteria

- **Given** a project's orphan batch where some entries' content already reached the tracked
  ledger by another path (an old, already-promoted orphan re-colliding against its own
  tracked twin), **When** `--fix` runs, **Then** those entries are silently excluded from
  the write (never re-promoted) while the rest of a clean batch — including a genuinely new
  orphan added since the last run — still promotes; any other collision (duplicate id, blank
  summary, a genuinely new duplicate summary within the batch) still hard-aborts the whole
  batch, unchanged.
- **Given** the fixed tool run for real, **When** it processes doctor's/steward's live
  Tier-3 files, **Then** the header-owned dashed-bullet truncation is fixed:
  `entry_id is not None` (header-owned) now checks `_KNOWN_FIELD_KEYS` first — a known-keyed
  dashed bullet is a continuation, not a new sibling; headerless blocks (`entry_id is None`)
  are untouched.

## Delivery Record

From `epics.md` Outcome (2026-08-28). Both fixes landed together. Adversarial review found
no HIGH/MEDIUM defects; `already_minted` is populated before validation; empty `to_write`
short-circuits before race-check/write/baseline-restamp. Fleet-wide `--fix` (clean, no
concurrent agents): doctor +72, herald +12, marshal +196, mason +21, steward +72;
atlas/scribe/warden clean no-ops.

**Bounded:** `deferred-work-check` combined `tier3-only-deferral`/`tier3-entry-unidentified`
count drops from 111 (post-8.5) to 70 — remaining are already-identified Tier-3 entries
never copied to a tracked ledger (`deferred_work_promote.py` orphan-only scope). Not claimed
resolved here.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass (station verify
  suite; contract mint, no new per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `27e7f340f6` (2026-08-28, "fix(doctor 8.6): DW-FU-8-4 closes -- fleet-wide deferred-work promotion unblocked"). Ledger row `8-6-dw-fu-8-4-closes-the-collision-abort-redesign-plus-the-parsing-gap-it-surfaced: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/spec-deferred-work-visibility/SPEC.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, `scripts/.deferred-work-baseline.json`, `scripts/deferred_work_promote.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py` (+1 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 8.6)

**Type:** bug • **Effort:** M • **Deps:** S-8.4, S-8.5 • **FR/AD:** FR-15 (spec-deferred-work-visibility, DOCTOR-CAP-46)
**Surface:** `scripts/deferred_work_promote.py` (`_BatchValidation`, `_validate_batch`,
`_promote_project`), `pyforge-doctor` `sources/chain.py` (`_consume_bulleted_field_block`),
`tests/scripts/test_deferred_work_promote.py`, `tests/unit/test_sources_chain_deferred_work.py`
**Note:** completes the "real fleet-wide `--fix` run" Epic 8's own closing note left explicitly
out of scope, blocked on `DW-FU-8-4` (logged at Story 8.4's landing): once a project promotes
once, the whole-batch-abort guard fires forever on the OLD, already-promoted orphan's own
now-expected re-collision, permanently blocking any genuinely NEW orphan added later. Live-
confirmed against all 8 real fleet projects at Story 8.4's landing — every one would abort
outright if `--fix` were run unscoped.
**Given** a project's orphan batch where some entries' content already reached the tracked
ledger by another path (an old, already-promoted orphan re-colliding against its own tracked
twin) **When** `--fix` runs **Then** those entries are silently excluded from the write (never
re-promoted) while the REST of a clean batch — including a genuinely new orphan added since the
last run — still promotes; any OTHER collision (duplicate id, blank summary, a genuinely new
duplicate summary within the batch) still hard-aborts the whole batch, unchanged.
**Given** the fixed tool run for real **When** it processes doctor's/steward's live Tier-3 files
**Then** a second, independent parsing bug surfaces: `_consume_bulleted_field_block` truncates a
header-owned entry whose fields are EVERY ONE its own dashed bullet (no indented-continuation
lines) at the second bullet, because any `_BULLET_START_RE` match is treated as a block-ending
sibling — even one whose own key is a recognized field of the SAME entry (doctor's
`DW-FU-12-4/5/5-2`, steward's `DW-FU-11-4`, all real, live-confirmed truncations). Fixed:
`entry_id is not None` (header-owned) now checks `_KNOWN_FIELD_KEYS` first — a known-keyed
dashed bullet is a continuation, not a new sibling; headerless blocks (`entry_id is None`) are
untouched.
**Status:** done

**Outcome (2026-08-28).** Both fixes landed together (the parsing bug was found investigating
why 4 real entries misclassified after the collision-abort redesign already worked in isolation
on synthetic fixtures). Adversarial review (2 independent agents, mutation-tested against the
true pre-fix code on both files) found no HIGH/MEDIUM defects in either change; confirmed the
`already_minted` id-reservation set is populated before validation, so an excluded
already-tracked entry's id stays correctly reserved for the rest of the batch; confirmed
`to_write` empty short-circuits before the race-check/write/baseline-restamp block, so a
fully-already-tracked project has zero side effects. One LOW residual (not live, not exercised
anywhere in the fleet's 8 real files) documented in the review: a header-owned block ending in a
known-keyed bullet immediately followed (no blank line) by a genuinely separate headerless entry
whose own first bullet also uses a known key would be misabsorbed as a continuation — no such
shape exists live today. **Process note, not a code defect:** the two review agents ran real,
mutating `--fix` commands against the SAME shared (non-isolated) working tree concurrently,
producing a transient "unreproducible collision" and a duplicate write that looked like a race
in the script — actually two of my own agents stepping on each other's writes/reverts in shared
state. Resolved by re-running the fleet-wide `--fix` once, cleanly, myself, in this session, no
concurrent agents: doctor +72, herald +12, marshal +196, mason +21, steward +72 promoted
(zero duplicate ids, heading counts match promotion counts exactly); atlas/scribe/warden clean
no-ops (all orphans already tracked). **Explicitly bounded:** `deferred-work-check`'s combined
`tier3-only-deferral`/`tier3-entry-unidentified` count drops from 111 (post-Story-8.5) to 70 —
all 70 remaining are already-identified Tier-3 entries (real `DW-*` ids, real `status:`/
`severity:`/`source_spec:` fields) that were simply never copied to any tracked ledger, a
structurally different gap `deferred_work_promote.py`'s orphan-only scope does not cover (see
the spec's Non-goals) — not claimed resolved by this story, named as a future capability.
