---
title: "Warden runs from the session default environment"
ticket: 2
status: in-review
baseline_revision: "81be35933bd52c2097e62b9e38ad185f3d1148c6"
---

# 22.2 result

UNIFY-CAP-5. Minted 2026-12-27 on the operator's approval of the CLI, MCP and cheat-sheet design (the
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

**Review 1, 2026-12-27, an independent session: FAIL.** Every clause of the verify line held; the change left pages that
say warden is not in `pyforge-guild`. Each finding and what it got:

| Finding | Severity | Answer |
| --- | --- | --- |
| `docs/reference/agents-md-on-trigger.md:162`, `docs/how-to/station-cli-operations.md:24`, `docs/how-to/scan-for-compliance-with-warden.md:27`, `docs/how-to/diagnose-with-doctor.md:27,127` say the guild lacks warden | medium | rewritten; `docs-site/src/content/docs` is a link to `docs/`, so the site copies are the same files |
| `tests/scripts/test_json_output_spellings.py:4-6,56` says the guild carries five stations and lacks warden | low | the wording now says the guild carries warden and warden's own suite owns its check |
| `scripts/docs_station_cli.py:16-18` names warden and mason as outside the guild | low | now names atlas alone |
| The Story covered STEWRD-REQ-13, inherited from Epic 22 | low | dropped from this Story; the epic's and Story 22.1's cover is `DW-steward-22-2-1` |
| pycosat's linux-64 purl changed from `compressed-mapping` to `hash-mapping` in the re-lock | low | kept: pixi's own metadata, version and build unchanged |

Owed: review 2 by a session that did not build this Story.
