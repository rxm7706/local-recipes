---
title: "37.3: `scribe capture` files each record's line under a hub"
type: 'fix'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'medium'
story: 37-3-scribe-capture-files-each-record-s-line-under-a-hub
spec: spec-pyforge-scribe
surface:
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/promote.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - src/shared/packages/pyforge-scribe/tests/unit/test_capture.py
  - src/shared/packages/pyforge-scribe/tests/unit/test_promote.py
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/contract.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-3-scribe-capture-files-each-record-s-line-under-a-hub.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-37-1-team-memory-moves-into-hubs.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/architecture/architecture-pyforge-scribe-2026-07-25/ARCHITECTURE-SPINE.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `capture()` appends every record's index line under a type heading of `.claude/memory/MEMORY.md`. After
Story 37.1 that file lists hubs only, so every capture would break CAP-1 as amended on 2026-11-28 and CAP-36's test,
and would grow the import every session pays for.

**Approach:** `capture()` gains `hub: str | None = None`. The hub is `memory_root / "hubs" / f"{hub or capture_type}.md"`.
Before any write, under the same lock, it checks the hub exists and has a `## Entries` heading; an unknown hub raises
`ValueError` naming the hubs that exist, and nothing is written. The index line, unchanged in form but linking
`../<type>/<slug>.md`, is appended as the last line of the hub's `## Entries` section. `MEMORY.md` is never read or
written. `scribe capture` gains `--hub NAME`, refused with exit 2 and the message when the hub is unknown, and
mutually exclusive with `--promote` and `--transcripts` as `--type` and `--text` are. `--promote` files each promoted
record under its type's hub. `contract.md` lists `--hub`. `CaptureResult.memory_index_line` keeps its name and holds
the hub line.

Ledger key: `37-3-scribe-capture-files-each-record-s-line-under-a-hub`. Type / Effort / Deps: fix / M / 37.1.

### Living CAP citations

- `spec-pyforge-scribe` CAP-1 (amended 2026-11-28): capture files each index line under a hub. AD-1 (append-only),
  AD-2 (promotion goes through `capture()`) and AD-3 (schema) hold as written.

## Boundaries & Constraints

**Always:** keep the lock, the no-clobber slug rule and the frontmatter writer; keep the CLI's exit codes in the
`scribe` domain.

**Never:** do not create a hub from `capture()`; a hub is a deliberate hand edit with its `MEMORY.md` line.

</intent-contract>

## Acceptance Criteria

- **AC1 — Capture and promotion tests pass.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_capture.py src/shared/packages/pyforge-scribe/tests/unit/test_promote.py -q` exits 0, with cases for: the type hub by default; a named hub; an unknown hub refused before any write; `MEMORY.md` byte-identical after a capture; the CLI's `--hub` and its exit 2.
- **AC2 — The contract lists the flag.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta -q -k contract` exits 0.
- **AC3 — Scribe's suites pass.** `pixi run -e pyforge-scribe pyforge-scribe-test` and
  `pixi run -e pyforge-scribe pyforge-scribe-live-test` exit 0.
- **AC4 — Lint and types.** `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Parent capability: `spec-pyforge-scribe` CAP-1 (amended 2026-11-28); FR-1.
- Dream: `docs/dreams/pyforge-scribe.md` § Realization log, the 2026-11-28 entry.
- Epic: Epic 37. Ledger key `37-3-scribe-capture-files-each-record-s-line-under-a-hub`, minted `in-progress`.
- Deps: 37.1.

## Spec Change Log

- 2026-11-28: minted with Epic 37.
