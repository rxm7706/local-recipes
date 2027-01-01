---
title: "a preserve snapshot commit has a fixed date"
ticket: 25
status: built
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 87.25 result

MARSHL-CAP-287. `P` is `src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py`, `T` is `src/shared/packages/pyforge-core/tests/unit/test_preserve_refs.py`.

## Fix

`P:90-91` and `P:380`, `P:383`: `snapshot_worktree_commit` sets `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` to `946684800 +0000` (2000-01-01T00:00:00+00:00) with the existing `pyforge-preserve` identity, so two snapshots of one dirty tree share one commit object.

## Acceptance

| Criterion | Evidence |
|---|---|
| BUG-01 | `P:380`, `P:383`; `T:158-165` reads `%at` and `%ct` as `946684800`. |
| BUG-02 | `T:168-175` snapshots one dirty tree twice, 1.1 seconds apart, and asserts one identity. On the baseline the two identities differed: `4706583ca98bd5833bcdc9c2c4b1dd8a328ea259` then `942a45f02525396e24af0fc9a8a5fdc32234acde`. |
| BUG-03 | Not used: the reproduction on the baseline produced two identities. |

### Red, before the code change

- `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_preserve_refs.py::test_snapshot_commit_carries_fixed_author_and_committer_dates src/shared/packages/pyforge-core/tests/unit/test_preserve_refs.py::test_two_snapshots_1_1_seconds_apart_share_one_identity -q --tb=short`: exit 1, `2 failed in 1.39s`. Dates were `1798772668`; identities `4706583ca98bd5833bcdc9c2c4b1dd8a328ea259` then `942a45f02525396e24af0fc9a8a5fdc32234acde`.

### Green

- The same two tests: exit 0, `2 passed in 1.29s`.
- `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_preserve_refs.py -q --tb=short`: exit 0, `42 passed in 13.07s`.
- `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/meta/test_public_contract.py -q --tb=short`: exit 0, `28 passed in 0.27s` (the two new `set` env vars are listed in `pyforge-core/contract.md`).

### Gates

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, `14599 passed, 17 skipped`, then `27 passed, 4 skipped`.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, `1053 passed`.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`: exit 0, `72 passed`.

### Not run

- Spec-surface stamp, memlog, `detectors-ci`, docs `verified:` bump for `docs/how-to/purge-preserved-refs.md` (that page lists `preserve_refs.py` and does not mention snapshot dates).
