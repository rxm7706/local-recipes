---
title: '37.2: The index test holds the two-tier shape'
type: 'feature'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'small'
story: 37-2-the-index-test-holds-the-two-tier-shape
spec: spec-pyforge-scribe
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
surface:
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-2-the-index-test-holds-the-two-tier-shape.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-1-team-memory-moves-into-hubs.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/models.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `tests/meta/test_team_memory_index.py` (Story 32.2) requires `MEMORY.md` to link every record and to
stay under 200 lines, on the stated ground that Claude Code truncates an imported file past 200 lines. After Story
37.1 the index lists hubs, so the test's rule is wrong for the tree; and the ground is not what Claude Code
documents (it truncates only auto memory's own `MEMORY.md`, at 200 lines or 25 KB; an `@` import loads whole and
warns past 200 lines).

**Approach:** Rewrite the test to hold CAP-36. `index_findings(memory_root)` returns one finding per fault, naming the
file, for each case of CAP-36's success: `MEMORY.md` links anything but `hubs/<name>.md`; a link does not resolve;
`MEMORY.md` passes 60 lines; a hub is not linked from `MEMORY.md` exactly once; one of the three type hubs
(`feedback`, `project`, `reference`) is missing; a hub has no `## Entries` heading or passes 200 lines; a hub links
something other than a record under `feedback/`, `project/` or `reference/`; a record is linked from no hub or from
more than one; a record does not parse with the nested `metadata.type`; a record's description carries `LANDED` or
starts `Traps met`. A fixture tree plants each case beside a clean twin. The module comment states the ground: the
tokens every session pays for the import, and Claude Code's 200-line warning.

Ledger key: `37-2-the-index-test-holds-the-two-tier-shape`. Type / Effort / Deps: feature (flag-exempt
detector-or-gate) / S / 37.1.

### Living CAP citations

- `spec-pyforge-scribe` CAP-36 (minted 2026-11-28; FR-55): this test is its success command.

## Boundaries & Constraints

**Always:** keep the module-level `pytestmark = pytest.mark.live_tree`; keep the schema check through `parse_capture_file`.

**Never:** do not read records outside `memory_root`; do not import from `pyforge.scribe.capture`.

</intent-contract>

## Acceptance Criteria

- **AC1 — The live tree passes.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q` exits 0.
- **AC2 — Each planted fault is named.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q -k test_index_guard_names` exits 0, one parametrized case per fault CAP-36 lists.
- **AC3 — The stated ground is the documented one.**
  `grep -c "truncates an imported file" src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` prints 0.
- **AC4 — Lint and types.** `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Parent capability: `spec-pyforge-scribe` CAP-36 (minted 2026-11-28); FR-55.
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-28 entry.
- Epic: Epic 37. Ledger key `37-2-the-index-test-holds-the-two-tier-shape`, minted `in-progress`.
- Deps: 37.1 (the live tree it judges).

## Spec Change Log

- 2026-11-28: minted with Epic 37.

## Review findings (round 1, 2026-11-28)

- **Minor, fixtures.** No fixture planted a hub linked twice or a hub line to a missing record, though the code caught both. Fixed: `hub-linked-twice` and `hub-links-a-missing-record` join `test_index_guard_names`.
- **Major (CI, carried by steward Story 117.45).** `pyforge-station-tests.yml` fired scribe's live half only for `MEMORY.md` and `feedback/`, so a capture under a project or reference hub would not run this test. Fixed in the same PR under steward's story.
