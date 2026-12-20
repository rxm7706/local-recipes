---
title: '117.33: Herald''s live half runs as four shards'
type: chore
ticket: 33
created: '2026-11-27'
status: done
story: 117-33-herald-s-live-half-runs-as-four-shards
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/pyforge-station-tests.yml'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `herald-live-test` runs three shards, split by pytest-split from `tests/durations/pyforge-herald.json`, which holds laptop timings. On the runner, herald's built-site tests cost two to three times those timings, so the three shards are equal only on a laptop. On PR #2436 the job took 111 s, the longest on that PR. By every test's runner time, printed by probe run 46072884555 (never merged), the third shard held about 215 s of tests for four xdist workers, against 184 s and 137 s, and took 66 to 72 s of tests where the others took 38 to 53 s.

**Approach:** the job's matrix runs groups 1 to 4 with `--splits 4`. With herald Story 63.1, which keeps a self-building test out of `test_site_shell.py`'s `shell` group (55 s alone), the runner times put at most about 150 s of tests in a shard and no xdist group above 40 s. The coverage gate already merges `herald-live*.json` by pattern, so it reads the fourth report unchanged.

Ledger key: `117-33-herald-s-live-half-runs-as-four-shards`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- The same tests run, each in one shard.

**Never:**
- Never change what a test asserts, or the coverage floors.

## Acceptance Criteria

**Given** a PR that runs herald's live half
**When** CI runs it
**Then** four shards run, every test once, and the gate passes on their merged reports

- **AC1 — The four groups hold every collected test once.** Run pytest-split's chunking over the collected live half with `--splits 4` (as in the Result below); expected: the groups' union is the collection and no test is in two.

- **AC2 — The durations-file and workflow tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_durations_files.py -q
  ```

</intent-contract>

## Result (2026-11-27)

- By the probe run's runner times over pytest-split's own chunking of the 839 collected tests, the four shards hold 150, 110, 126 and 151 s of tests, with xdist groups of at most 24.8, 35.0, 14.9 and 39.2 s. Three shards held 184, 137 and 215 s.

## Criteria from v6 epics.md (Story 117.33)

As the operator whose PR waits on herald's longest live shard,
I want herald's live half split four ways on CI,
So that no shard holds far more of the runner's test time than four workers clear.

**Type:** chore • **Effort:** S • **Deps:** 117.21, herald 63.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.github/workflows/pyforge-station-tests.yml`
**Spec:** `planning-artifacts/specs/spec-117-33-herald-s-live-half-runs-as-four-shards.md`
**Given** herald's built-site tests cost two to three times their laptop timings on the runner, so three shards balanced by the laptop file left the third with about 215 s of tests for four workers (66 to 72 s of tests, the job 111 s)
**When** the `herald-live-test` job runs four shards (`--splits 4`, groups 1 to 4)
**Then** by the runner's own test times each shard holds at most about 150 s of tests and no xdist group more than 40 s
**And** the same tests run, each once, and the coverage gate merges every shard's report as before
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8364, the archived Story 117.33's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
