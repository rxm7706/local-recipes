---
title: "The front door runs a roster station that is not installed here in its own environment"
ticket: 2
status: in-review
baseline_revision: "eabffb79eebb0fe28cbbfc3e4651dcfd76e5c5c8"
---

# 71.2 result

CORE-CAP-18, MARSHL-REQ-272 and MARSHL-REQ-226. Minted 2026-12-27 on the operator's rulings of that date (the marshal
Dream's entry): the design approved, and "On by default, with the guards". `D` is
`src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py`, `T` is `src/shared/packages/pyforge-core/tests/unit/test_dispatch.py`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Re-run in the installed environment, exit code passed through | `D:237` (`rerun_argv`), `D:277` (`main` catches `NotInstalledError`, `D:71`) | `T:350`, run red against `D` at the baseline (8 of 32 failed), then `pixi run --frozen -e pyforge-core python -m pytest T` | 32 passed; exit 5 returns 5 with exactly `pixi run --as-is --manifest-path <manifest> -e pyforge-atlas pyforge atlas run --pipelines x` |
| Refuses as CORE-CAP-11 otherwise | `D:237` | `T:211` (now `environ={}`), `T:393` (not installed, outside a workspace, already a re-run), `T:402` (no pixi) | passed; the refusal is unchanged and nothing runs |
| The guard reaches a real child | `D:294` | `T:424`, a real subprocess and a fake pixi | the child sees `PYFORGE_FRONT_DOOR_RERUN=1`; its exit 7 is the front door's |
| Kill switch `pyforge.marshal.front_door_rerun`, ON everywhere | `src/platform/config/flags.json:828`, the three sections of `flag-overlays.json`, `D:61` | `T:411`; `src/shared/packages/pyforge-marshal/tests/unit/test_retrofit_flags.py:451` (`flag_states`, both red at the baseline); core `test_flags.py` clocks and per-environment tables; the platform's `_SHIPPED_BOOLEANS` | passed in both states; `platform-ci-local-test` exit 0 |
| Live | — | `pixi run --frozen -e pyforge-guild pyforge atlas --help` | exit 0 (2 before), one stderr line: `pyforge: atlas is not installed here; running it in -e pyforge-atlas` |
| Contract | `pyforge-core/contract.md` (public names, the flag row, the four `PIXI_*` reads and the guard) | `pyforge-core-live-test` (`test_public_contract.py`) | 2306 passed |
| Suites | — | `pyforge-core-package-test`, `pyforge-core-live-test` in `-e pyforge-core`; `pyforge-marshal-test`, `pyforge-marshal-live-test` in `-e pyforge-marshal`; `lint-types` | exit 0 each |

## Review

**Review 1, 2026-12-27, an independent session: PASS.** The guards, the kill switch, the exit-code pass-through and
the chain held; the new tests red against the parent, and each guard's mutation reds exactly one test; the four suites
and the live atlas check exit 0. Each finding and what it gets:

| Finding | Severity | Answer |
| --- | --- | --- |
| `spec-surface-check` exits 2 on this commit's governed paths: no `Surface reconcile` line or stamp | medium | owed before the push: reconcile lines on the marshal, steward, doctor and scribe memlogs, then scoped stamps (the stamps step of PR 60) |
| The re-run argv (`D:260`) has no `-x`, so a pixi task named `pyforge` would run in place of the binary | low | `-x` added after `--as-is`, the repository's spelling (`D:257`); the argv tests in `T` and atlas's `test_cli_front.py`, red first, and the companion's CORE-CAP-18 section and `D`'s docstrings with it |
| `scripts/ci_pause_drift.py:67-68` reports only stderr's first line, now the re-run notice | low | the hint skips a `pyforge: ` line (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ci_pause_drift.py`); a `re-run-notice-first` case, red first |
| Turning `pyforge.marshal.front_door_environment` off also turns the re-run off; the contract does not say so | low | said in the flag's row |
| `rerun_argv` reads `environ` six times; `shutil.which` and the child read `os.environ` | low | bound once; `shutil.which` searches its `PATH` and the child's environment spreads it; the no-pixi test now drives the seam with an empty `PATH`, red against the old code. The public-contract scanner (`tests/meta/test_public_contract.py`) now follows a name bound to `os.environ` and a spread of an expression holding it (a new test, red first), which lists `PATH` (`dispatch`) and the older `PYTHONPATH` read (`process`) in the contract |
| A stray space at `contract.md:361`; an over-long line at `:95`; `_LATER_KILL_SWITCHES` out of date order | low | fixed |
| The inner `UnknownEnvironmentError` catch (`D:279-283`) cannot fire | info | removed: the switch reads at `D:204` first, so the second read cannot fail |
| A re-run station's own usage error also exits 2 | info | kept: the stderr notice tells them apart |
| `baseline_revision` and the flag inventory headers name `eabffb79`, the parent before a rebase | info | kept: the record of where it was built |

After the answers: `pyforge-core-package-test` 655 passed and `pyforge-core-live-test` 2,315 passed in `-e pyforge-core`;
doctor's suite 3,673 passed in `-e pyforge-doctor`; the marshal front-door retrofit tests 4 passed; `lint-types` exit 0.
