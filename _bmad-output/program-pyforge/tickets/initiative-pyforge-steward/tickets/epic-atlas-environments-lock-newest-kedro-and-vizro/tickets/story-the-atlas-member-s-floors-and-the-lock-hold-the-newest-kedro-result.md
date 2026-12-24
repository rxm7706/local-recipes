---
title: "180.1: the atlas member's floors and the lock hold the newest Kedro and Vizro"
ticket: 1
status: done
interactive: true
review: none
---

# 180.1 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-REQ-88 — the floors | `src/shared/packages/pyforge-atlas/pixi.toml:35` `kedro >=1.9.0`, `:36` `kedro-datasets >=9.6.0`, `:37` `kedro-dagster >=0.8.1`, `:61` `duckdb >=2.0.1`, `:73` `vizro >=1.0.1`, `:78` `dagster >=1.13.28`; the same six in `src/shared/packages/pyforge-atlas/pyproject.toml`; `pixi.toml:2832` `kedro-telemetry >=0.9.0` in the atlas feature | `tests/packaging/test_dependency_completeness.py` (it holds the member's two manifests to one pin for each library both declare) | 88 passed |
| STEWRD-REQ-88 — the lock | `pixi.lock:6261` `kedro-1.9.0`, `:6578` `vizro-1.0.1`, `:6144` `flask-caching-2.4.1`, and the record of each other environment and platform | `pixi exec --spec pixi=0.85.0 -- pixi lock`, on main's lock (1158e2b1) with this branch's floors; then `pixi lock --check` under the same pixi | exit 0; then "Lock-file was already up-to-date", exit 0 |
| what moved | the lock of `origin/main` (1158e2b1) and this branch's, each environment's records compared by a script | every environment and platform of both locks | ten pairs differ, the ten of `pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full` (three platforms each) and `pyforge-foundry-full-stack` (linux-64). Each lost `kedro-1.6.0`, `vizro-0.1.60`, `kedro-telemetry-0.8.0` and `flask-caching-2.5.1` and gained `kedro-1.9.0`, `vizro-1.0.1`, `kedro-telemetry-0.9.0` and `flask-caching-2.4.1`, with the `pyforge-atlas` source record re-keyed for its new run requirements. No other environment's record set changed; the record counts are equal. Some records kept their file and changed one line of their data, the `source=` of a `purls` entry (lxml, jiter, platformdirs, pydantic-core, markupsafe, pynacl); the `kedro` and `vizro` records gained a purl |
| the test fails on the lock as it stood | `src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py:38` `REQUIREMENT_FLOORS`; `:71` `_declared_floor`; `:95` `_locked`; `:124` and `:133` the two parametrised tests | the test file before any floor or lock moved | `6 failed, 1 passed`: "kedro is floored at 1.5.0, below STEWRD-REQ-88's 1.9.0"; "vizro is floored at 0.1.59"; "neither ... declares kedro-telemetry"; and for each of the three libraries "below the floor ..., or not locked once", naming `kedro 1.6.0`, `vizro 0.1.60` and `kedro-telemetry 0.8.0` on every environment and platform |
| the test passes after the move | the same file | `pixi run --frozen -e pyforge-steward python -m pytest` on that file and steward's trigger-map test | `76 passed` |
| the lock installs in a clean clone | `git clone --shared` of this branch at `f1ab82ed` into a folder outside the repository | `pixi exec --spec pixi=0.85.0 -- pixi install -e pyforge-atlas --locked` | exit 0; the environment lists `kedro 1.9.0`, `vizro 1.0.1`, `kedro-telemetry 0.9.0`, `flask-caching 2.4.1`, `dagster 1.13.28` |
| dagster would not move | `src/shared/packages/pyforge-atlas/pixi.toml:74` to `:78`, the comment and the floor | a trial lock on a copy of the manifests outside the repository, with `dagster >=1.13.35`, under pixi 0.85.0; `pixi search` of `dagster-dg-cli` and `dagster-dg-core` 1.13.28 to 1.13.35 | the trial failed on `osx-arm64-min`: `kedro-dagster 0.8.1 would require dagster-dg-cli *`, and `dagster-dg-cli 1.13.35 would require typer <0.26, for which no candidates were found`. 1.13.29 to 1.13.35 of both packages require `typer <0.26`; 1.13.28 does not. The estate's solve group locks `typer 0.27.2` on linux-64 and win-64 and `0.29.2` on osx-arm64-min |
| the export | `environment.yaml` | `pixi exec --spec pixi=0.85.0 -- pixi project export conda-environment -e build`, compared with the file | equal: the `build` environment carries none of the four records |
| the pin checks | `pixi.toml:1377` `pin-policy-check`, `pixi.toml:1410` `pixi-version-check` | each with `pixi run --frozen -e pyforge-guild` | exit 0 each |
| lint, detectors and steward's suites | `pixi.toml` tasks `lint-types`, `detectors-ci`, `pyforge-steward-test`, `pyforge-steward-live-test` | each with `pixi run --frozen`, the first two in `pyforge-guild`, the suites in `pyforge-steward`, on `01c91e41` | `lint-types` exit 0; `detectors-ci` exit 0; the package half exit 0 (3025 passed, 3 skipped; 33 passed); the live half exit 1 on one test, `test_oracle_map.py::test_every_steward_test_module_is_named`: the new test module was named by no row of the oracle map. It is named on the STEWRD-CAP-167 row (`41dd43db`), and that test file then passed (15 passed) |
| the Spec surface | the initiative memlogs of atlas, scribe and steward | `pixi run --frozen -e pyforge-guild spec-surface-check` before and after one Surface reconcile line a Spec | exit 0 both times; 689 presumed-drift findings before, 676 after, none left on a path this change touches. No stamp: a scoped stamp of each governing Spec refuses on paths main changed before this branch (for `steward/pyforge-unifying-strategy`, `src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py`), and those are another change's to reconcile |

## Notes

- The Story's check asked for one floor a library across the member's two manifests. `tests/packaging/test_dependency_completeness.py` already held that for every package, so the new test holds only what nothing read: the lock, and the floors against the requirement.
- The lock was written twice: once on the lock of `c8d9f0e1`, and again on main's lock after pull request 20 merged. Both runs moved the same four records.
- `pyforge steward estate reconcile`, run after the manifest edits, regenerated the pixi-tasks page and the environment matrix, and stopped at its doctor stamp with exit 3. It also rewrote `recipes/bmad-suite/recipe.yaml`, which is no part of this change and was put back.

## Review

2026-12-24, one independent reviewer on `origin/main...d3aad4a5`, a session that had not built the Story and wrote nothing in the tree.

- Sound, as the reviewer ran it: the lock moves only `kedro`, `vizro`, `kedro-telemetry` and `flask-caching` and the `pyforge-atlas` source records, in ten environment and platform pairs; the new test's functions fail on main's tree for all three libraries and for the floors, and pass on the branch; the member's two manifests agree on every floor.
- Should-fix: four places said a later lock takes a newer `dagster` once upstream lifts its requirement. A lock keeps a record its spec allows, so they now say the floor is raised and the lock written again.
- Note: "the estate locks typer 0.27.2" was true of two platforms; osx-arm64-min locks 0.29.2. The rows and the Dream entry say so. The finding on `dagster` stands on either.
- Operator's call, as the reviewer named it: the operator's words were "for all libraries", and this Story moves the Kedro family. The Dream entry now lists the atlas member's other floors that the lock holds below conda-forge's newest and the one trial that was run on them.

2026-12-24, a second independent reviewer on `01c91e41`, the commit that answered the first: PASS, nothing blocks.

- Should-fix, on this file: three line references were stale after a comment line and the merge of main (`dagster` at `:78`; the two pin checks at `pixi.toml:1377` and `:1410`). Corrected above.
- Should-fix: the Dream entry's paragraph on the floors below the newest was true and not complete. It now says what was not compared: the atlas feature's own declarations in the root `pixi.toml`, and `python`.
- Sound, as the reviewer read the lock: `typer` 0.27.2 on linux-64 and win-64 and 0.29.2 on osx-arm64-min; the lab holds `kedro-mcp` 0.1.2 with `fastmcp` 4.2.10.
