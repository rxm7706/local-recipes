---
title: "Windows can check out every tracked name"
ticket: 10
status: built
interactive: false
review: none
baseline_revision: "bdafeb4ddfec58ca102ee228c81450613c5a72ff"
---

# 211.10 result

## Status notes

- 2027-01-02: result file opened at `draft`. No plan file sits beside this Story.
- 2027-01-02: status moved to `ready-for-dev`. Uniqueness check: renaming `:` to `__` keeps all eighteen names unique; no collision with an existing oracle-map file; each capability id stays unique.
- 2027-01-02: status moved to `in-progress`. Tests written and run red before the fix.
- 2027-01-02: status moved to `in-review`. The eighteen names are renamed, the helper writes Windows names, and `checkout-portability-check` exits 0 on this tree.
- 2027-01-02: status moved to `built`. The check is a repo detector (`DETECTOR = {"scope": "repo"}`) so `detectors-ci` can invoke it. Spec-surface allowlists `scripts/checkout_portability_check.py`. Docs pages whose sources moved were re-verified.

## Uniqueness

Renaming `:` to `__` keeps each of the eighteen file names unique. The eighteen capability ids stay unique because the id inside each file keeps its colon. No proposed name collides with an existing oracle-map file. Evidence: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/uniqueness.txt`.

The longest tracked path stays 242 characters, so `core.longpaths` stays.

## Red then green

### Helper

Red command:

```
pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py::test_oracle_decision_path_writes_a_windows_file_name -q -p no:cacheprovider --no-cov
```

Exit code: 1. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/red-helper.txt`. The helper still wrote `spec-pyforge-unifying-strategy:UNIFY-CAP-15.yaml`.

Green command: the same. Exit code: 0. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/green-helper.txt`.

### Scripts tests

Red command:

```
pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_checkout_portability_check.py -q -p no:cacheprovider --no-cov
```

Exit code: 1. Five failed, one passed. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/red-scripts.txt`. The first `test_no_repository_exits_2` passed because a missing script is Python exit 2. The test was then strengthened to require the script file and the text `cannot judge`.

Strengthened cannot-judge red command:

```
pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_checkout_portability_check.py::test_no_repository_exits_2 -q -p no:cacheprovider --no-cov
```

The script was held aside for that run. Exit code: 1. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/red-cannot-judge.txt`.

Green command: the scripts file. Exit code: 0. Six passed. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/green-scripts.txt`.

### Live tree before the rename

```
python3 scripts/checkout_portability_check.py
```

Exit code: 1. All eighteen paths named. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/live-check-before-rename.txt`.

### Live tree after the rename

```
pixi run --frozen -e pyforge-guild checkout-portability-check
```

Exit code: 0. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/live-check-after-rename.txt`.

`/usr/bin/python3 scripts/checkout_portability_check.py` also exited 0 (Python 3.14.4).

## Operator patch

The session hook refused agent writes to `scripts/gate_flags.toml`, `src/platform/config/flags.json` and `src/platform/config/flag-overlays.json`. The registration of `pyforge.steward.gate.checkout_portability_check` (permanent, default on, overlays on in dev, staging and production) is the operator patch:

`/home/rxm7706/.cache/pyforge/scratch/w5-211-10/operator-flag-registration.patch`

Until that patch lands, a missing key reads on, so the check still runs. Flag-gate for a built Story needs the key in the tree.

## Suites

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` exit 0. 3370 passed, 4 skipped; then 33 passed. Re-run after the detector registration also exit 0, same counts. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/steward-test-2.txt`.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exit 0. 2740 passed, 4 skipped; then 75 passed. Re-run also exit 0, same counts. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/steward-live-test-2.txt`.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` exit 0. 72 passed. Re-run also exit 0. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/trigger-map-2.txt`.

## Closeout gates

- `scripts/detectors.py --list` first exited 1: `scripts/checkout_portability_check.py` looked like a detector and declared no `DETECTOR`. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/detectors-list-gap.txt`.
- After `DETECTOR = {"scope": "repo"}`, `scripts/detectors.py --list` exit 0 and names `checkout_portability_check` with task `checkout-portability-check`. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/detectors-list-after-detector.txt`.
- `pixi run --frozen -e pyforge-guild spec-surface-check` exit 0 after the allowlist line. Warnings only. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/spec-surface-check-5.txt`.
- `pixi run --frozen -e pyforge-guild docs-currency-check` exit 0 after re-verify. Output: `/home/rxm7706/.cache/pyforge/scratch/w5-211-10/docs-currency-check-3.txt`.
- WHILE `pyforge.doctor.narrowed_docs_checks` is on, the spec-surface stamp writes nothing.

## Windows checkout

`.github/workflows/test-windows.yml` gains job `full-checkout-proof` on `workflow_dispatch`. `core.protectNTFS false` left `test-windows.yml` and `bmad-recipes.yml`. `core.longpaths` stays. The pull request links the real Windows run after dispatch. No fake run is recorded here.
