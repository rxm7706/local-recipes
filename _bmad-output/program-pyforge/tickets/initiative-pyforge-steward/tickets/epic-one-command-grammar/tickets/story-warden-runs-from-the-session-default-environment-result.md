---
title: "Warden runs from the session default environment"
ticket: 2
status: in-review
baseline_revision: "81be35933bd52c2097e62b9e38ad185f3d1148c6"
---

# 22.2 result

STEWRD-REQ-13 and UNIFY-CAP-5. Minted 2026-12-27 on the operator's approval of the CLI, MCP and cheat-sheet design (the
steward Dream's entry of that date). `T` is `src/shared/packages/pyforge-steward/tests/meta/test_guild_environment_stations.py`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The guild carries warden | `pixi.toml:975-978` | `T:41`, `T:57`, run red before the change (3 failed, 2 passed), then `pixi run --frozen -e pyforge-steward python -m pytest -m live_tree T` | 5 passed |
| The lock agrees | `pixi.lock`, re-locked with `pixi lock` (pixi 0.87.0) | `T:49`; a per-environment comparison of the lock's package sets before and after | Only `default` and `pyforge-guild` gain packages (13 on linux-64, 12 on osx-arm64-min and win-64: pyforge-warden, deptry, osv-scanner, cyclonedx-python-lib and their dependencies); no package leaves or changes version in any environment |
| `pyforge warden` answers in the session default | the router, unchanged | `pixi run --frozen -e pyforge-guild pyforge warden --help`; `… warden scan --help`; `… pyforge --help` | exit 0, 0 (2 and 127 before); the router lists warden under stations and only atlas as not installed |
| Doctor's warden seam evaluates | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:84`, unchanged | `pixi run --frozen -e pyforge-guild doctor check --json` | warden's own checks report (deptry and osv-scanner ok, osv-db fail: no offline database on this machine); before, one finding said warden was absent. Exit 2 either way. No detector reads this seam (`scripts/detectors.py`, `docs/reference/detectors.md`), so `detectors-ci` does not move |
| `environment.yaml` | regenerated | `pixi workspace export conda-environment -e build` | byte-identical: it exports the `build` feature, which this change does not touch |
| Generated pages | `docs/reference/station-cheat-sheet.md`, `docs/reference/roadmap.md`, the env matrix of `docs/dreams/pyforge-unifying-strategy.md` | `docs-station-cli`, `docs-roadmap`, `python scripts/pixi_env_matrix.py --update --dream docs/dreams/pyforge-unifying-strategy.md` | the cheat sheet prints warden's help in place of its placeholder; the matrix reads 325 packages for `default` and 337 for `pyforge-guild` |

## Review

Owed: an independent review by a session that did not build this Story.
