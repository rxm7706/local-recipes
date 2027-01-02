---
title: "Windows can check out every tracked name"
ticket: 10
status: done
interactive: false
review: none
baseline_revision: "bdafeb4ddfec58ca102ee228c81450613c5a72ff"
---

# 211.10 result

Covers STEWRD-CAP-217 and STEWRD-REQ-90. Context is the Story ticket.

## Status notes

- 2027-01-02: result file opened at `draft`. No plan file sits beside this Story.
- 2027-01-02: status moved to `ready-for-dev`. Uniqueness check: renaming `:` to `__` keeps all eighteen names unique; no collision with an existing oracle-map file; each capability id stays unique.
- 2027-01-02: status moved to `in-progress`. Tests written and run red before the fix.
- 2027-01-02: status moved to `in-review`. The eighteen names are renamed, the helper writes Windows names, and `checkout-portability-check` exits 0 on this tree.
- 2027-01-02: status moved to `built`. The check is a repo detector (`DETECTOR = {"scope": "repo"}`) so `detectors-ci` can invoke it. Spec-surface allowlists `scripts/checkout_portability_check.py`. Docs pages whose sources moved were re-verified.
- 2027-01-02: independent review of `47e608b13` was NOT CLEAR. One blocker: `.agents/memory/feedback/a-new-scripts-check-py-file-declares-detector-scope-repo-or.md` named detector `scripts/detectors.py`, which `test_live_team_memory_is_current` does not accept. Status moved to `in-progress` for that send-back.
- 2027-01-02: send-back 1 names `tests/scripts/test_detectors_doctor_sources.py` on that Enforcement line. `test_live_team_memory_is_current` exit 0. `pyforge-scribe-test` exit 0. `pyforge-scribe-live-test` exit 0. `detectors-ci` exit 0. Status moved back to `built`.
- 2027-01-02: independent re-review of `9996c6eec` was CLEAR. PR #131 merged as `b9a32e176`. `tickets.py mark` set this Story `done`. STEWRD-CAP-217 stays `(ready 2026-12-27)`.

## Uniqueness

Renaming `:` to `__` keeps each of the eighteen file names unique. The eighteen capability ids stay unique because the id inside each file keeps its colon. No proposed name collides with an existing oracle-map file.

The longest tracked path stays 242 characters, so `core.longpaths` stays.

## Red then green

### Helper

Red command:

```
pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py::test_oracle_decision_path_writes_a_windows_file_name -q -p no:cacheprovider --no-cov
```

Exit code: 1. The helper still wrote `spec-pyforge-unifying-strategy:UNIFY-CAP-15.yaml`.

Green command: the same. Exit code: 0.

### Scripts tests

Red command:

```
pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_checkout_portability_check.py -q -p no:cacheprovider --no-cov
```

Exit code: 1. Five failed, one passed. The first `test_no_repository_exits_2` passed because a missing script is Python exit 2. The test was then strengthened to require the script file and the text `cannot judge`.

Strengthened cannot-judge red command:

```
pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_checkout_portability_check.py::test_no_repository_exits_2 -q -p no:cacheprovider --no-cov
```

The script was held aside for that run. Exit code: 1.

Green command: the scripts file. Exit code: 0. Six passed.

### Live tree before the rename

```
python3 scripts/checkout_portability_check.py
```

Exit code: 1. All eighteen paths named.

### Live tree after the rename

```
pixi run --frozen -e pyforge-guild checkout-portability-check
```

Exit code: 0.

`/usr/bin/python3 scripts/checkout_portability_check.py` also exited 0 (Python 3.14.4).

## Operator patch

The session hook refused agent writes to `scripts/gate_flags.toml`, `src/platform/config/flags.json` and `src/platform/config/flag-overlays.json`. The operator registered `pyforge.steward.gate.checkout_portability_check` in commit `1673d76aa`: unprotected gate row, permanent, default on, overlays on in dev, staging and production.

`pixi run --frozen -e pyforge-guild flag-gate-check` exit 0. `python scripts/flag_gate_check.py --spec` on this Story exit 0, verdict pass.

## Suites

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` exit 0. 3370 passed, 4 skipped; then 33 passed. Re-run after the detector registration also exit 0, same counts.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exit 0. 2740 passed, 4 skipped; then 75 passed. Re-run also exit 0, same counts.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` exit 0. 72 passed. Re-run also exit 0.
- After the operator flag commit: `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q -p no:cacheprovider` exit 0. 4 passed.
- After the operator flag commit: `pixi run --frozen -e platform-ci-test python -m pytest src/platform/tests/test_openfeature_file_flags.py -q -p no:cacheprovider` exit 0. 60 passed.

## Closeout gates

- `scripts/detectors.py --list` first exited 1: `scripts/checkout_portability_check.py` looked like a detector and declared no `DETECTOR`.
- After `DETECTOR = {"scope": "repo"}`, `scripts/detectors.py --list` exit 0 and names `checkout_portability_check` with task `checkout-portability-check`.
- `pixi run --frozen -e pyforge-guild spec-surface-check` exit 0 after the allowlist line. Warnings only.
- `pixi run --frozen -e pyforge-guild docs-currency-check` exit 0 after re-verify.
- WHILE `pyforge.doctor.narrowed_docs_checks` is on, the spec-surface stamp writes nothing.
- `pixi run --frozen -e pyforge-guild detectors-ci` first exited 1 on four findings of this Story: the flag key missing from the tree, `full-checkout-proof` running python before the estate Python setup, the result file naming no covered id, and home-folder citations in the result file. The last three are fixed on this tree.
- After the operator flag commit, `detectors-ci` exited 1 on docs-currency: three authored pages that list `src/platform/config/flag-overlays.json` still read `verified: 2027-01-01`. Those pages were re-read against the overlay diff, which only adds `pyforge.steward.gate.checkout_portability_check: "on"` in each environment, and their `verified:` dates moved to 2027-01-02.
- After that re-verify, `pixi run --frozen -e pyforge-guild docs-currency-check` exit 0 and `pixi run --frozen -e pyforge-guild detectors-ci` exit 0.

## Windows checkout

`.github/workflows/test-windows.yml` gains job `full-checkout-proof` on `workflow_dispatch`. `core.protectNTFS false` left `test-windows.yml` and `bmad-recipes.yml`. `core.longpaths` stays. Job `full-checkout-proof` passed at https://github.com/rxm7706/local-recipes/actions/runs/53326340725/job/165146416610: checkout of `47e608b13` wrote every tracked path. The workflow run concluded failure because sibling job `detect-recipes` exited 1 on an empty recipe list. No fake run is recorded here.
