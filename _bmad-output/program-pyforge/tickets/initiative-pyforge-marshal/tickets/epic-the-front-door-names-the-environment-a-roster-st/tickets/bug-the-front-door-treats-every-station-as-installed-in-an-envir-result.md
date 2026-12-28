---
title: "The front door treats every station as installed in an environment that installs none"
ticket: 3
status: in-review
baseline_revision: "571a8322bc2c37ac83d17d2c4a90003bff5020c4"
---

# 71.3 result

CORE-CAP-11, CORE-CAP-18 and MARSHL-REQ-226. Minted 2026-12-27 on the operator's ask of that date (the marshal Dream's entry).
`D` is `src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py`, `T` is
`src/shared/packages/pyforge-core/tests/unit/test_dispatch.py`.

## Fix

`D:172-179`: when no station distribution is installed, the source-tree fallback keeps only a station whose console script
sits beside the running interpreter. An explicit `script_map` or `packages_root` is unchanged.

## Acceptance

| Criterion | Evidence |
|---|---|
| BUG-01 | `D:179`; `T:464` maps only the station carried beside the interpreter. |
| BUG-02 | `T:471` re-runs `pyforge atlas --help` in `-e pyforge-atlas`; live, `env PATH=/usr/bin:/bin pixi run --frozen -e pyforge-core pyforge atlas --help` printed `pyforge: atlas is not installed here; running it in -e pyforge-atlas` and exited 0 (127 before). |
| BUG-03 | The same command with the guild's `bin` on `PATH` re-ran in `-e pyforge-atlas` (before: the guild's `pyforge-atlas`, exit 0). |
| BUG-04 | `T:208`, `T:298` green; `pixi run --frozen -e pyforge-guild pyforge doctor --version` printed `doctor 0.1.0`, exit 0. |
| BUG-05 | `T:464` and `T:471` failed with `D:179` absent (2 failed), pass with it. |
| BUG-06 | Not used: the reproduction failed on the baseline. |

Runs: pyforge-core package 657 passed, live 2,315 passed; pyforge-marshal 31 and live 1,056 passed; `lint-types` exit 0.
