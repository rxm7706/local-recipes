---
id: 3
type: story
title: "scribe's open deferral rows from the move's Epic are triaged"
parent: epic-scribe-s-converted-history-passes-v7-s-rules
covers: [STEWRD-CAP-200]
okrs: []
invariants: []
created: '2026-12-19'
spec: spec-pyforge-scribe
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py", "src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py", "src/shared/packages/pyforge-scribe/tests/unit/test_recall.py", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py", "src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py", "src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py", "src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py", "src/shared/packages/pyforge-scribe/README.md", "docs/how-to/schedule-the-scribe-nightly-compile.md", "docs/reference/agent-memory-lifecycle.md", "docs/how-to/configure-your-coding-agent.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml
  - docs/dreams/pyforge-steward.md
after: []
refined: true
hitl: false
risk: medium
---

# scribe's open deferral rows from the move's Epic are triaged

## Description

Scribe's Epic 44, the move to the BMAD v7 ticket tree, left 41 rows of the station's deferred-work ledger `status: open` (8 medium, 33 low). Each is fixed, closed as obsolete or retired on a `path:line` read in this Story, or kept open with a written reason (operator rulings (dh) and (di) of 2026-12-18; fix-now is the default).

## Requirements

- **STEWRD-CAP-200 — Count first:** WHEN the build starts, the plan shall record the open `DW-scribe-44-` rows by severity.
- **STEWRD-CAP-200 — Every row:** WHEN the Story is done, no `DW-scribe-44-` row except a waiting row shall read `status: open` without a `verified:` line.
- **STEWRD-CAP-200 — Reason cited:** WHEN a row stays open, its `verified:` line shall cite a `path:line` or a command with its exit code.
- **STEWRD-CAP-200 — Closed on evidence:** WHEN a row is closed as obsolete or retired, its `resolution:` line shall cite a `path:line` read in the Story.
- **STEWRD-CAP-200 — Fixed with its line:** WHEN a code change fixes a row, the same commit shall set the row `status: resolved` with a `fixed:` resolution.
- **STEWRD-CAP-200 — Test first:** WHEN a code change fixes a row, the plan shall record its new test failing without the fix.
- **STEWRD-CAP-200 — Fix proved:** WHEN a row reads `fixed:`, `prove-rows --per-hunk` shall exit 0 on its commit.
- **STEWRD-CAP-200 — Right verdict word:** WHEN a row's remedy is only a test or only text, its resolution shall read `pinned:` or `corrected:`.
- **STEWRD-CAP-200 — Shared files:** IF a fix needs a file the lane does not own, THEN the build session shall keep the row open and list the file.
- **STEWRD-CAP-200 — Waiting rows:** IF a row's location is under `_bmad-output/program-pyforge/`, THEN the build session shall leave the row unchanged.
- **STEWRD-CAP-200 — Suites pass:** WHEN the Story is done, each of `pyforge-scribe-test` and `pyforge-scribe-live-test` shall exit 0 in the `pyforge-scribe` environment.

## Invariants & Boundaries

- Must not change: a requirement line, a dated Dream entry, an archive copy, a row's `summary`, `evidence`, `location` or `severity`, or any row outside the `DW-scribe-44-` headings.
- Must not change: a file of another station, and `pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`, `.claude/**`, `.agents/**`, `docs/governance/**` and `_bmad/**`; a row whose fix needs one stays open.
- Must not change: a resolution line's text to hold a commit SHA, since the hunk-survival check reads any SHA a line of the branch ever held.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| Count first | the ledger at the Story's start | 41 open rows, 8 medium and 33 low | the plan's starting count |
| Every row | the `DW-scribe-44-` rows after the Story | each is `resolved`, or `open` with a `verified:` line | the plan's table of outcomes; `pixi run -e pyforge-guild deferred-work-check` |
| Reason cited | each row kept open | a `path:line` or a command with its exit code | the same check |
| Closed on evidence | each row closed as obsolete or retired | a `path:line` read in the Story | the plan's table |
| Fixed with its line, test first | each fixed row | its commit holds the code, the test and the `resolved` line; the test failed without the fix | the plan's red records |
| Fix proved | each `fixed:` row | `prove-rows --per-hunk` exit 0; `hunk-survival-check` exit 0 | the two commands |
| Shared files | each row that needs one | a line in the proposals file, the row open | the proposals file |
| Suites pass | scribe's two suites | exit 0 | `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` |

Verify: `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` exits 0, and `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md, section Description (HARD boundaries)
- ledger — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md, the `### DW-scribe-44-` headings
- rulings — docs/dreams/pyforge-steward.md, entry "2026-12-18 — The operator rules that one pull request carries the released Stories and the move's open deferrals", rulings (dh) and (di)

## Notes

- ruling (dh): one triage Story per station, under its rewrite Epic
- ruling (di): every row, low ones included
- Decision: 2026-12-19 — the Story is the second of two the lane builds after Stories 45.1 and 45.2; it follows Story 45.4 (the compile reads the capabilities companion), which changes `compile.py`, `test_compile.py` and the fixture, so a row naming those files is read against them.
