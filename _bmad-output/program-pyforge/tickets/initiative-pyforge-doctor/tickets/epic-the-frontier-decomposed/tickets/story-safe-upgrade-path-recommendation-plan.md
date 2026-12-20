---
title: 'Safe upgrade-path recommendation -- `Prescription.safe_upgrade_target` (FR-13, AD-10)'
type: feature
ticket: 4
created: '2026-08-07'
status: done
review_loop_iteration: 1
followup_review_recommended: false
context: [
  '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md',
  '{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md',
  '{project-root}/src/shared/packages/pyforge-doctor/src/pyforge/doctor/prescribe.py',
  '{project-root}/_bmad-output/projects/pyforge-doctor/implementation-artifacts/spec-3-2-rank-the-actionable-partition.md',
]
warnings: [
  'The architecture spine (AD-10) names this field `next_safe_version`; the epics.md Story 4.4 AC text (identical wording repeated in the task brief that drove this implementation pass) names it `safe_upgrade_target`. This story follows epics.md''s literal AC wording as the more specific, story-level authority -- see Design Notes for the full reasoning and the deviation record.',
  'No current Source producer''s evidence carries an `upstream_version`/`pypi_current_version` field (same gap `_classify_blast_radius`, Story 3.2, already documented) -- this resolves to `(None, ...)` for every Finding gathered by today''s live axes. Directly testable with synthetic evidence; not a bug.',
]
---

<intent-contract>

## Intent

**Problem:** A Prescription today ranks and names a root cause, but stops short of naming a concrete next version -- "here's a ranked problem" instead of "update to X.Y.Z."

**Approach:** `pyforge.doctor.prescribe.recommend_safe_upgrade(finding)` -- a pure function (AD-4/AD-10 preserved: zero new subprocess/MCP calls, no new imports) reading ONLY `finding.evidence`'s already-gathered version fields (the SAME `upstream_version`/`pypi_current_version`/`latest_conda_version` keys Story 3.2's `_classify_blast_radius` already reads). Returns `(target, reason)`: a version string when confidently known (patch/minor bump, no breaking-change signal), else `None` with a reason ALWAYS populated. Single-hop only -- reuses `_classify_blast_radius`'s existing patch/minor/major/unknown/current classification rather than inventing a second heuristic; a `"major"` jump is explicitly not confidently safe. Wired into `__main__._build_prescriptions` for every Prescription.

## Boundaries & Constraints

**Always:**
- `safe_upgrade_target`/`safe_upgrade_reason` are BOTH always present as keys in the serialized Prescription (schema `required`), `reason` populated even when `target` is `null` -- mirrors `rank`/`rank_factors`'s own paired value+explanation convention.
- Single-hop: this Finding's OWN next version only -- reuses `_classify_blast_radius`, never a second traversal or a multi-package graph walk.
- `prescribe.py` stays a pure function over already-gathered data (AD-4) -- no new imports added to the module (confirmed by the unchanged `test_prescribe_pure_function.py` sanctioned-import-set assertion).

**Never:**
- Never a guessed version standing in for missing confidence -- a `"major"` version jump, an explicit `evidence["breaking_change"]` signal, or missing/unparseable version evidence all resolve to `(None, <reason>)`.
- Never a new evidence vocabulary -- reads only keys `_classify_blast_radius` already reads.
- Never trigger a new fetch inside `prescribe` itself.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| No `upstream_version`/`pypi_current_version` in evidence | Today's live default | `(None, "no upstream target version available...")` | No error |
| Patch bump, no breaking-change signal | `1.2.3 -> 1.2.4` | `("1.2.4", "patch version bump, no known breaking-change signal")` | No error |
| Minor bump, no breaking-change signal | `1.2.3 -> 1.3.0` | `("1.3.0", "minor version bump, ...")` | No error |
| Major version jump | `1.2.3 -> 2.0.0` | `(None, "...major-version jump...spans too much ground...")` | No error |
| Explicit `breaking_change` signal | Any bump size | `(None, "a breaking-change signal is present...")` -- overrides even a small bump | No error |
| Unparseable version strings | `"not-a-version"` | `(None, "no single confidently-known next-safe version...")` | No error |
| `diagnose --prescribe --json` | Any run | Every prescription carries `safe_upgrade_target`/`safe_upgrade_reason` keys, schema-valid | Self-validated before stdout |
| Human-readable `--prescribe` render | Any run | A "safe upgrade: X (reason)" or "safe upgrade: none -- reason" line per prescription | No error |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/prescribe.py` -- EDIT. New `recommend_safe_upgrade(finding)` function, appended after `name_root_cause` -- no new imports.
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py` -- EDIT. `Prescription` gains `safe_upgrade_target: str | None = None`/`safe_upgrade_reason: str | None = None` (defaulted, so every pre-Epic-4 construction site keeps working unchanged); `to_json_dict` always emits both keys.
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json` -- EDIT. `#/$defs/prescription`'s `required` list + `properties` gain both fields.
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py` -- EDIT. `_build_prescriptions` calls `prescribe.recommend_safe_upgrade` per Finding; `_emit_text`'s prescription-section render gains a "safe upgrade" line per FR-9 parity.
- `src/shared/packages/pyforge-doctor/tests/unit/test_prescribe_safe_upgrade.py` -- NEW. Full AC matrix, pure-function level.
- `src/shared/packages/pyforge-doctor/tests/unit/test_cli_diagnose.py` -- EDIT. CLI-level wiring proof (confidently-known + null cases), schema-validated.
- `src/shared/packages/pyforge-doctor/tests/unit/test_models.py` -- EDIT. `test_prescription_to_json_dict_shape` updated for the two new keys (default `None`); two new dedicated tests for default-backward-compat and round-trip.

## Design Notes

**The field-name deviation (the one genuinely non-obvious call in this story):** the architecture spine's AD-10 text (written 2026-08-02, before Stories 4.1-4.4 were fleshed out into full ACs) says the field is `next_safe_version`. The subsequently-authored epics.md Story 4.4 AC text -- the more specific, story-level decomposition, and the exact wording repeated verbatim in the task brief driving this implementation pass -- says `safe_upgrade_target`. These two authoritative-looking sources disagree on a bare naming choice (the SEMANTICS are identical in both). Resolved by following epics.md/the task brief (`safe_upgrade_target`) as the more specific and more recently-authored authority for a story-level implementation detail, treating AD-10's `next_safe_version` as an early placeholder name superseded by the story's own AC text -- the architecture spine itself explicitly defers "exact member naming" to "epics/stories" for its OTHER Epic 4 additions (AD-9's Source member name, AD-8's exact CLI surface), so treating AD-10's field name the same way is consistent with the spine's own stated deferral pattern, not an unreviewed departure from it. Flagged explicitly in this spec's `warnings` for visibility.

**Why `recommend_safe_upgrade` reuses `_classify_blast_radius` rather than a second heuristic:** Story 3.2 already built and tested a patch/minor/major/unknown/current classifier over the exact same evidence shape this story needs. AC2's "spans multiple major-version jumps" scenario maps directly onto `_classify_blast_radius`'s own `"major"` label -- reusing it keeps ONE version-comparison heuristic in the module instead of two subtly-different ones that could drift apart.

**Why an explicit `breaking_change` evidence key overrides even a small (patch/minor) bump:** a small version-number delta is a WEAK proxy for "safe" -- semantic versioning is a convention, not a guarantee, and a Finding's own evidence may carry a more direct signal than the version numbers alone. No current live producer sets this key (same "forward-compatible hook, not yet live" framing `partition()`'s own `waived`/`fix_available` hooks already use) but it's directly testable with synthetic evidence and becomes live the moment a future producer starts setting it.

## Verification

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`

**Actual results (2026-08-07):** full suite green (403 total after all four Epic 4 stories). 8 new `test_prescribe_safe_upgrade.py` tests + 2 new CLI-level tests + 2 new/updated `test_models.py` tests all pass; `test_prescribe_pure_function.py`'s sanctioned-import-set assertion still passes unchanged (no new imports added to `prescribe.py`).

## Review Triage Log

### 2026-08-07 -- Self-review pass (adversarial re-read of the diff)

- intent_gap: 0
- bad_spec: 0
- patch: 0
- defer: 0
- reject: 1 (the AD-10/epics.md field-name conflict -- resolved per Design Notes above, not deferred, but recorded here since it is a genuine documentation inconsistency the next architecture-doc sync pass should reconcile: either AD-10 should be updated to `safe_upgrade_target`, or a note added cross-referencing the story-level override)

Checked specifically for: exception handling (`recommend_safe_upgrade` has zero exception surface -- pure `dict.get`/string comparisons over already-validated `Finding.evidence`, delegates version parsing entirely to the already-reviewed `_classify_blast_radius`/`_leading_numeric_release`, which themselves return `None`/`"unknown"` rather than raising on unparseable input); silent drops (N/A -- this function has no collection to iterate, it's a per-Finding computation); docstring-vs-behavior drift (re-read the docstring's own three-condition "confidently known" list against the code -- matches: concrete target present, no breaking_change signal, blast_label in {patch, minor}); AD-4 purity (confirmed via `git diff prescribe.py` -- zero new import lines; `test_prescribe_pure_function.py`'s sanctioned-set assertion passes unchanged, proving no accidental import crept in); backward compatibility (confirmed every pre-Epic-4 `Prescription(...)` construction site in the existing test suite -- `test_prescribe_partition.py`/`test_prescribe_rank.py`/`test_prescribe_root_cause.py` never construct `Prescription` directly, only `test_models.py` and `__main__.py` do, both updated).

**Follow-up review recommendation: false** -- the field-name deviation is the one open item, and it's a documentation-sync note for a future pass, not a code defect; behavior is fully tested both at the pure-function and CLI-wiring layers.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `ff89063c64` (2026-08-14, "mason: environment check review patches (Story 4.4, second pass)"); also `337506c1df` (2026-08-14, "mason: environment check (Story 4.4)"); also `37e1c54c2e` (2026-08-07, "doctor: sync sprint-status ledger — Epic 4 done (Stories 4.1-4.4)"). Ledger row `4-4-safe-upgrade-path-recommendation-fr-13: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `pixi.lock`, `src/shared/packages/pyforge-mason/pixi.toml`, `src/shared/packages/pyforge-mason/src/pyforge/mason/cli.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/engines/condalock.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/environment.py`, `src/shared/packages/pyforge-mason/src/pyforge/mason/errors.py`, `src/shared/packages/pyforge-mason/tests/meta/test_no_config_file.py`, `src/shared/packages/pyforge-mason/tests/unit/test_engines_condalock.py`, `src/shared/packages/pyforge-mason/tests/unit/test_errors.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 4.4)

As an **operator**,
I want a Prescription to name a specific next-safe-version target when one is confidently known,
So that "update to X.Y.Z" replaces "here's a ranked problem" as the last mile of the worklist.

**Acceptance Criteria:**

**Given** an actionable Prescription (Story 3.2's ranked output) for a package where atlas's `behind-upstream` data names a next release with no known breaking-change signal, **When** rendered, **Then** the Prescription includes a `safe_upgrade_target` field naming that version.

**Given** the same case but atlas's data spans multiple major-version jumps with no clear single "next safe" version, **When** rendered, **Then** `safe_upgrade_target` is explicitly `null`/absent with a stated reason — never a guessed version standing in for missing confidence.

**Given** `pyforge.doctor.score` (or wherever this recommendation is computed), **When** it runs, **Then** it is single-hop only — this package's own next version, never a transitive resolution across multiple packages (a meta-test or code-review-gated invariant asserts no multi-package graph traversal exists in this module, keeping the PRD §5 "no real dependency-graph resolver" non-goal intact).

**Given** `pyforge.doctor.prescribe`, **When** the upgrade-path recommendation is added, **Then** `prescribe` remains a pure function over already-gathered data (AD-4 preserved) — the recommendation is computed from data Epic 2's gather filters already produced, not a new fetch triggered inside `prescribe` itself.

---

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-8` and `DOCTOR-REQ-13` (FR-13). Restored `DOCTOR-CAP-8` through the PRD arrow `FR-13 ← DOCTOR-CAP-8` and the coverage map row of `archive-v6/epics.md` line 147 (`FR-13` -> this Epic); `DOCTOR-REQ-13` on `archive-v6/epics.md` line 435: Story 4.4's heading names `FR-13`.
