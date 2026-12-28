---
title: "Warden runs from the session default environment"
ticket: 2
status: done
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
| `pyforge warden` answers in the session default | the router, unchanged | `pixi run --frozen -e pyforge-guild pyforge warden --help`; `… warden scan --help`; `… pyforge --help` | exit 0, 0 (2 and 127 before) and 2, the router's usage exit; the router lists warden under stations and only atlas as not installed (none since atlas Story 33.3) |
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

**Review 2, 2026-12-27, an independent session: FAIL.** All five verify commands exited 0 and every review-1 answer
held; more lines still said warden runs outside the guild. Atlas Story 33.3 has since put atlas's front in the guild
too, so each answer states today's guild:

| Finding | Severity | Answer |
| --- | --- | --- |
| `docs-site/src/content/dossier/dossier.yml:373-375` says atlas and warden run in their own environments | medium | the guild carries all eight stations, atlas as its front alone |
| `src/shared/packages/pyforge-warden/tests/meta/test_json_output_spellings.py:3-4` says warden is installed only in its own environment | low | now says the repo-root test leaves warden's parser to this suite |
| `pixi.toml` `docs-station-cli` description names atlas/mason/warden and "five guild-hosted stations"; `docs/how-to/pixi-tasks.md` renders it | low | rewritten for all eight; `pixi-tasks.md` regenerated; `docs/reference/station-cheat-sheet.md` regenerated, now with atlas's front |
| `scripts/deck_facts.py:436-437` says atlas and warden are not in the Guild env | low | the aside dropped |
| `.agents/memory/feedback/never-importorskip-a-station-module-in-repo-scripts-tests.md` and its hub line say the guild lacks atlas and warden | low | corrected to atlas's engine; the record gains its Enforcement line, its kept-list row goes and `KEPT_ROW_LIMIT` falls to 272 |

**Review 3, 2026-12-27, an independent session: FAIL.** Every verify clause, every earlier answer and every check
command held; one more page split the stations by environment. Each finding and what it got:

| Finding | Severity | Answer |
| --- | --- | --- |
| `docs/how-to/station-cli-operations.md:42-43` runs six stations in the guild and atlas and warden in their own | medium | one line: any of the eight stations in `-e pyforge-guild` |
| `docs/governance/machine-readiness.yaml` `station-clis` probes six guild CLIs, none for warden or atlas; `docs/tutorials/onboard-a-machine.md:136` samples the same | low | the row probes `warden --version` and `pyforge atlas --version` in the guild too (both exit 0); the sample shows them; `station-clis-own-env` stays for their own environments |
| `tests/scripts/test_json_output_spellings.py:5` lists six stations as the guild's | low | the guild carries all eight; the file names the five parsers it builds |
| `src/shared/packages/pyforge-core/tests/unit/test_dispatch.py:63` calls `GUILD_FIVE` the guild | low | now a synthetic five-station map |
| This file's row for `pyforge warden` gives two exit codes for three commands | low | `pyforge --help`'s 2, its usage exit, added |

The sweep after it also found `pixi.toml`'s guild banner listing six stations; it now says all eight.

**Review 4, 2026-12-27, an independent session: PASS.** Every earlier answer held; the verify line and every check
command exited as expected; the sweep, by phrasing and by station-name list, found no live line that leaves warden or
atlas's front out of the guild. Each finding and what it gets:

| Finding | Severity | Answer |
| --- | --- | --- |
| Doctor's warden install hint (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/warden.py:44-48`) names `-e pyforge-doctor` and `-e pyforge-foundry-full`, not the session default | low | names `pixi run -e pyforge-guild doctor check` first; `test_sources_warden.py` asserted twice that the hint leaves the guild out, the last such claim, and now asserts it names it (red against the old hint) |
| `src/shared/packages/pyforge-core/tests/unit/test_dispatch.py:64,199` still names the synthetic map `GUILD_FIVE` | low | renamed `SYNTHETIC_FIVE` |

Done 2026-12-27: UNIFY-CAP-5 carries no ready marker, so nothing ships.
