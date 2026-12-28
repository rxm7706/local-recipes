---
title: "Atlas installs as its front alone, and its pipeline engine is an extra"
ticket: 3
status: done
baseline_revision: "cea7c3f18970bf6819dd4c423393d4d58842f1e7"
---

# 33.3 result

ATLAS-CAP-74 and ATLAS-REQ-83. Minted 2026-12-27 on the operator's rulings of that date (the atlas Dream's entry):
an engine-neutral thin front, Kedro as a conda and pip extra, a gate rule for base modules and extras, and atlas in
the guild thin, "go"; and, that evening, the Kedro launch moved into one adapter. `P` is
`src/shared/packages/pyforge-atlas`, `F` is `P/src/pyforge/atlas`, `G` is
`tests/packaging/test_dependency_completeness.py`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The front answers without the engine | `F/cli_front.py:27` (`VERBS`), `:34` (`engine_installed`), `:59` (`answer`); `F/__main__.py:56`; `F/__init__.py:28` (the pandas pin only with pandas) | `P/tests/unit/test_cli_front.py:61-104`, each case in a child whose engine imports fail and which asserts none loaded | 7 passed; written and run red before `cli_front.py` existed (8 with review 1's launch-failure case) |
| One adapter imports Kedro | `F/engine_kedro.py:93` (`launch`), `:20` (`discover_cli_verbs`); `F/__main__.py:62` | `P/tests/unit/test_cli_front.py:139`, red with the launch still in `__main__.py` | passed; `test_main_dispatch.py`, `test_retrofit_flags.py`, `test_public_contract.py` and the exit-code test (now over all three CLI modules) pass |
| Kedro is an extra in both manifests | `P/pyproject.toml:18` (`dependencies = ["pyforge-core"]`), `:25`, `:91` (`[tool.pyforge.install-split]`); `P/pixi.toml:37`, `:43` | `G:722`, `G:738`, `G:755`, `G:768` (red before the manifests split); a mutation adding `import pandas` to `cli_front.py` | 119 passed; the mutation reds `G:738` and the completeness test |
| The guild carries atlas thin; `-e pyforge-atlas` unchanged | `pixi.toml:983` (guild), `pixi.toml:2846` (`extras = ["kedro"]`) | `pixi lock` with pixi 0.87.0, package sets diffed per environment and platform; `src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py:64`, `:77`, red against the baseline's manifest and lock | only `default` and `pyforge-guild` gain `pyforge-atlas` on linux-64, osx-arm64-min and win-64; no version moves anywhere; the guild holds no kedro or pandas |
| Readers of member dependencies read extras | `scripts/llms_full_check.py` (`station_run_deps`), `scripts/pin_policy_lib.py` (`station_package_ranges`), steward `test_atlas_environments_lock.py` | `tests/scripts/test_llms_full_check.py`, `tests/scripts/test_pin_policy_check.py` (both new tests red first); `llms-full-check`, `pin-policy-check` | exit 0 each (`llms-full-check` was 1 after the split) |
| Live | — | `pixi run --frozen -e pyforge-guild pyforge-atlas --help`; `… pyforge atlas run --help` | exit 0 listing `ipython`, `package`, `run`; the verb re-runs in `-e pyforge-atlas` with one stderr line |
| Suites | — | `pyforge-atlas-test`, `pyforge-atlas-live-test` in `-e pyforge-atlas`; `pyforge-steward-test`, `pyforge-steward-live-test` in `-e pyforge-steward`; `pyforge-core-package-test`, `pyforge-core-live-test` in `-e pyforge-core` (after review 1: 655 and 2,314 passed); `lint-types` | exit 0 each, but steward's live half reds `test_capability_ledger_live.py` (rule 7) for ATLAS-CAP-74 and CORE-CAP-18 until Stories 33.3 and 71.2 read done |
| The lock installs from a clean clone | — | `pixi install --locked -e pyforge-guild` and `-e pyforge-atlas` in a `git clone --shared` at `3d58bbb9e` | exit 0 each |
| Generated pages | — | `docs_station_cli.py --check` and `docs-currency-check` after the build | exit 1 and 2: the cheat sheet still said atlas is not on PATH in the guild, and the roadmap lacked ATLAS-CAP-74; both regenerated in `77903a5c8`, then exit 0 each |

## Review

**Review 1, 2026-12-27, an independent session: FAIL.** All nine verify clauses held (the gate's tests red against
the parent and under two mutations; the lock adds only `pyforge-atlas` to `default` and `pyforge-guild`); one existing
test went red. Each finding and what it got:

| Finding | Severity | Answer |
| --- | --- | --- |
| `cli_front.py:87` runs the child with `subprocess.run`; pyforge-core's `tests/meta/test_process_sole_ownership.py` reds it (core's suite was not in the Suites row) | high | the child runs through `pyforge.core.process.PosixProcess` with `inherit_stdio`, as the front door does; a launch failure is one line and exit 1 (`test_a_re_run_that_cannot_launch_fails_in_one_line`, red first on the traceback); `cli_front.py` leaves the no-inline-IO exempt set, which it no longer needs; core's suites join the evidence |
| The skill cites `pyproject.toml:L85` for the console script, now `L95-L96` | low | both anchors moved |
| The skill files `discover_cli_verbs` under `__main__.py` and says any argv goes to Kedro | low | an `engine_kedro.py` heading; the Kedro sentence says "with the `kedro` extra installed", and a sentence cites the front for the case without it |
| `docs/reference/station-cheat-sheet.md:25` is stale at `3d58bbb9e` | low | regenerated in `77903a5c8`; the commits land together in PR 60 |
| `engine_installed()` probes only `kedro` | info | kept: a partial extra fails in Kedro's own import, as any broken install does |
| A re-run passes back the child's exit code, which may fall outside 0/1/2/130 | info | kept: the core front door does the same (CORE-CAP-18) |

**Review 2, 2026-12-27, an independent session: PASS.** Every review-1 answer held; with `3d58bbb9e`'s
`cli_front.py` swapped into a scratch copy, only `test_a_re_run_that_cannot_launch_fails_in_one_line` reds; the
skill's anchors read right; the eleven commands exit 0. Each finding and what it got:

| Finding | Severity | Answer |
| --- | --- | --- |
| `contract.md`'s `pyforge atlas` exit row does not name `1` for a re-run that cannot launch | low | named |
| The skill's Architecture bullet and exit-code paragraph do not name the front | info | both name it |
| The skill's `pyforge-atlas ipython  # the pyforge front door has no stdin` is stale | info | now `pyforge atlas ipython`: piped `print("stdin-ok")` reaches the shell through the front door; the README's comment on the same line no longer says the binary is needed |
| `returncode == 1` alone would pass under the revert | info | kept: the `Traceback` assertion catches it, as the mutation showed |
| Kedro's INFO banner precedes `run --help` | info | kept: Kedro's own behaviour |

Done 2026-12-27: ATLAS-CAP-74 shipped (`scripts/bmad_v7_fold.py --ship`).

Coverage, 2026-12-27 (the full pre-flight's `pyforge-atlas-coverage-gate`): `cli_front.py` read 31.6% and `__init__.py`
72.7% in the unit report, under the 80% floor, since the front's cases run in a child interpreter coverage does not see.
In-process cases of `answer`, `engine_installed` and the package's import without pandas now hold both at 100%
(`src/shared/packages/pyforge-atlas/tests/unit/test_cli_front.py`, 16 passed).
