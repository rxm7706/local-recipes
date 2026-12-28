---
title: "Atlas installs as its front alone, and its pipeline engine is an extra"
ticket: 3
status: in-review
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
| The front answers without the engine | `F/cli_front.py:26` (`VERBS`), `:33` (`engine_installed`), `:58` (`answer`); `F/__main__.py:56`; `F/__init__.py:28` (the pandas pin only with pandas) | `P/tests/unit/test_cli_front.py:61-104`, each case in a child whose engine imports fail and which asserts none loaded | 7 passed; written and run red before `cli_front.py` existed |
| One adapter imports Kedro | `F/engine_kedro.py:93` (`launch`), `:20` (`discover_cli_verbs`); `F/__main__.py:62` | `P/tests/unit/test_cli_front.py:139`, red with the launch still in `__main__.py` | passed; `test_main_dispatch.py`, `test_retrofit_flags.py`, `test_public_contract.py` and the exit-code test (now over all three CLI modules) pass |
| Kedro is an extra in both manifests | `P/pyproject.toml:18` (`dependencies = ["pyforge-core"]`), `:25`, `:91` (`[tool.pyforge.install-split]`); `P/pixi.toml:37`, `:43` | `G:722`, `G:738`, `G:755`, `G:768` (red before the manifests split); a mutation adding `import pandas` to `cli_front.py` | 119 passed; the mutation reds `G:738` and the completeness test |
| The guild carries atlas thin; `-e pyforge-atlas` unchanged | `pixi.toml:983` (guild), `pixi.toml:2846` (`extras = ["kedro"]`) | `pixi lock` with pixi 0.87.0, package sets diffed per environment and platform; `src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py:64`, `:77`, red against the baseline's manifest and lock | only `default` and `pyforge-guild` gain `pyforge-atlas` on linux-64, osx-arm64-min and win-64; no version moves anywhere; the guild holds no kedro or pandas |
| Readers of member dependencies read extras | `scripts/llms_full_check.py` (`station_run_deps`), `scripts/pin_policy_lib.py` (`station_package_ranges`), steward `test_atlas_environments_lock.py` | `tests/scripts/test_llms_full_check.py`, `tests/scripts/test_pin_policy_check.py` (both new tests red first); `llms-full-check`, `pin-policy-check` | exit 0 each (`llms-full-check` was 1 after the split) |
| Live | — | `pixi run --frozen -e pyforge-guild pyforge-atlas --help`; `… pyforge atlas run --help` | exit 0 listing `ipython`, `package`, `run`; the verb re-runs in `-e pyforge-atlas` with one stderr line |
| Suites | — | `pyforge-atlas-test`, `pyforge-atlas-live-test` in `-e pyforge-atlas`; `pyforge-steward-test`, `pyforge-steward-live-test` in `-e pyforge-steward`; `lint-types` | exit 0 each, but steward's live half reds `test_capability_ledger_live.py` (rule 7) for ATLAS-CAP-74 and CORE-CAP-18 until Stories 33.3 and 71.2 read done |
| The lock installs from a clean clone | — | `pixi install --locked -e pyforge-guild` and `-e pyforge-atlas` in a `git clone --shared` at `3d58bbb9e` | exit 0 each |
| Generated pages | — | `docs_station_cli.py --check` and `docs-currency-check` after the build | exit 1 and 2: the cheat sheet still said atlas is not on PATH in the guild, and the roadmap lacked ATLAS-CAP-74; both regenerated in `77903a5c8`, then exit 0 each |

## Review

Owed: an independent review by a session that did not build this Story.
