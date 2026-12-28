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

Owed: an independent review by a session that did not build this Story.
