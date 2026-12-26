---
title: 'The verify_scope primitive'
type: feature
ticket: 6
created: '2026-08-23'
status: done
shipped_ref: 'PR #691 / 54425c84f4'
updated: '2026-08-23'
context: []
warnings: []
baseline_revision: e922ab953b2f
followup_review_recommended: true
deferred: []
---

<intent-contract>

## Intent

Story 20.7 will hard-wire guards; this story only ships the shared primitive.

**Approach:** Implement `verify_scope(root, expected_slug)` as one shared module. Placement (import path vs Genesis COPIED-MANAGED copy) is this story's design decision under never-two-parallel-copies — document it. Three file reads + string compares; no subprocess. Do not implement 20.7 guard hard-fail wiring yet.

## Acceptance Criteria

- Marker + both symlinks all at slug B → `verify_scope(root, "A")` returns `ScopeDrift` naming found-vs-expected.
- Unrecognized symlink-target shape → drift reporting `"unrecognized"` (never inferred agreement).
- All three agree on expected slug → returns `None`.
- No subprocess; cheap enough for a write-skill preflight.
- Single module home documented; no second parallel copy.
- Does not implement 20.7–20.10 (guards still soft/legacy until 20.7).

## Boundaries & Constraints

**Never:** Two parallel copies of the primitive. Never implement 20.7 hard-fail wiring in this story. Finalize marshal ledger only. Do not touch steward 16-3 / PR #688.

</intent-contract>

## Design Notes

### never-two-parallel-copies — placement decision

**Chosen home:** `pyforge.marshal.scope`
(`src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py`)

| Option | Verdict |
|--------|---------|
| Import path under `pyforge.marshal` (this choice) | **Selected.** One module both 20.7 callers can import; monorepo already installs `pyforge-marshal` via pixi. |
| Under `pyforge.marshal.core` | **Rejected.** AD-4 forbids I/O in `core/**`; this primitive is three filesystem reads. |
| Standalone under `scripts/` only | **Rejected.** `cli/init.py` would either path-hack or reimplement; recreates the divergent-pair failure mode. |

Import-path keeps a single source of truth; stdlib-only (`dataclasses` + `pathlib`) keeps the door open for Genesis delivery without a marshal dependency in foreign checkouts — without shipping two copies today.

**Out of scope (20.7):** Do not replace `desync_warning` / MRS-INIT-003 hard-fail behavior yet. DW-1-4-2 stays open until 20.7 closes it.

## Code Map

| Path | Role |
|------|------|
| `src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py` | **Sole** `verify_scope` + `ScopeDrift` + `UNRECOGNIZED` implementation |
| `src/shared/packages/pyforge-marshal/tests/unit/test_verify_scope.py` | Agree / A-vs-B / unrecognized / missing / no-subprocess AST matrix |
| `…/cli/init.py` (`_slug_from_symlink_target`, MRS-INIT-003) | Legacy hard guard — **unchanged** this story |
| deferred-work-ledger `DW-1-4-2` | Reference only; closeout is 20.7 |

## Tasks

- [x] Add `pyforge.marshal.scope` with `verify_scope` / `ScopeDrift` / `"unrecognized"` fail-closed parsing
- [x] Document never-two-parallel-copies placement (module docstring + this Design Notes)
- [x] Unit tests: agree → `None`; B-vs-A → `ScopeDrift`; unrecognized shapes → `"unrecognized"`
- [x] Run unit tests (pass)
- [x] Review patches: UNRECOGNIZED expected-slug false-pass; UnicodeDecodeError; is_symlink OSError; `.`/`..` slugs
- [ ] ~~Close DW-1-4-2~~ → story 20.7

## Verification

- Unit matrix: agree→None; A-vs-B→ScopeDrift; unrecognized→`"unrecognized"`
- No subprocess in implementation (AST import/attr scan in `test_verify_scope.py`)
- Related marshal tests green; CI detectors/linter/named-module-gates as applicable

## Review Triage Log

### 2026-08-23 — Review pass
- intent_gap: 0
- bad_spec: 0
- patch: 7: (high 1, medium 2, low 4)
- defer: 2: (high 0, medium 1, low 1)
- reject: 6: (high 0, medium 0, low 6)
- addressed_findings:
  - `[high]` `[patch]` `expected_slug == "unrecognized"` false-pass on missing triangle — refuse UNRECOGNIZED as successful expected
  - `[medium]` `[patch]` catch `UnicodeDecodeError` on marker read → UNRECOGNIZED
  - `[medium]` `[patch]` wrap `path.is_symlink()` OSError → UNRECOGNIZED
  - `[low]` `[patch]` reject `.` / `..` symlink slug segments
  - `[low]` `[patch]` tests: empty marker, non-symlink occupant, non-UTF-8 marker, expected-token collision
  - `[low]` `[patch]` record placement decision on parent CAP Spec (open_questions → decisions)

## Auto Run Result

Status: done

Summary: Shipped sole `pyforge.marshal.scope.verify_scope` / `ScopeDrift` primitive (MARSHL-CAP-75). Placement = import path under `pyforge.marshal` (not `core/`, not Genesis twin, not `scripts/`-only). Review patches closed fail-closed edge cases. Guards and DW-1-4-2 remain for 20.7.

Files changed:
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py` — sole primitive
- `src/shared/packages/pyforge-marshal/tests/unit/test_verify_scope.py` — unit matrix (14 tests)
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-loop-cannot-lose-work-and-a-landing-is-alway/tickets/story-the-verify-scope-primitive-plan.md` — design notes + triage

Review findings: 7 patches applied; 2 deferred (legacy parallel bodies until 20.7; planning-only vs both-links widening); 6 rejected (noise / overkill / by-design).

Follow-up review recommendation: true (patched high=1; score N/A once high present).

Verification: `pixi run -e pyforge-marshal pytest …/test_verify_scope.py -q` → 14 passed.

Residual risks: legacy guards still soft until 20.7; DW-1-4-2 still open.

## Criteria (Story 20.6)


## Covers

The entry covers `MARSHL-CAP-75` and `MARSHL-REQ-40` (FR-190).
