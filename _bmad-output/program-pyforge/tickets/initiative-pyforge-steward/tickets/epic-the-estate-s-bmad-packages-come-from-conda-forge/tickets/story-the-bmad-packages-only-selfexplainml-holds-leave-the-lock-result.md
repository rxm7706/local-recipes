---
title: "the bmad packages only SelfExplainML holds leave the lock"
ticket: 2
status: in-progress
deferred:
  - summary: "Warden's optional scanner `tea-test-review` runs a command that no environment holds, so WARDEN-CAP-23 and the Warden half of STEWRD-CAP-33 cannot be met until the operator rules whether the advisory is retired or run through the skill `bmad-tea-test-review`."
    evidence: >-
      2026-12-24. Found by the review of steward Story 173.2, which took TEA's conda package, the one that carries the
      command, out of the lock (`pixi.lock` names no record of it). Read while answering that review: the scanner looks
      the command up on `PATH`
      (`src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:225`), and when it is absent the plugin
      adds no note (`src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:376`). Measured on a folder
      with a `[modules.tea]` table: `warden scan --format json --warn-only` prints the same bytes with
      `WARDEN_OPTIONAL_SCANNERS=tea-test-review` and without it, exit 0 both times, so the report does not say that the
      scanner did not run; only `warden scan --self-check` says that the binary is not on `PATH`. The scanner is off by
      default, and no gate reads it. The review lens of the same name follows the skill since that Story
      (`_bmad/custom/bmad-review.toml:57`), so the Marshal half of STEWRD-CAP-33 does not rest on the command. Severity
      high: whoever enables the scanner gets no result and no word of it, and no other way to run it is left. Closes
      when the operator has ruled and either the scanner leaves with the two capability lines reworded, or it runs the
      skill, with a test shown red first.
    location: src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py:225
    severity: high
---

## Outcome

`pixi.lock` takes every bmad package from conda-forge (STEWRD-CAP-214, STEWRD-REQ-82). The ten packages that only SelfExplainML holds left every dependency table of `pixi.toml`, and the lock lost exactly their ten records. TEA's skills, its record and the roster are as they were, and Skill Forge stays at 12.0.0.

- **Environments.** `bmad-suite-full` left with its feature, as the Story says. `bmad-ui` left too, which the Story does not say: it held the two dashboards and the PostgreSQL pin one of them needed, and its two tasks ran commands of those packages.
- **The review lens.** `tea-test-review` in `_bmad/custom/bmad-review.toml` keeps its code, its refusal without `[modules.tea]` and its way of resolving `min_score`. It now has the reviewing session follow the skill `bmad-tea-test-review` in its headless form. The pixi task of that name is gone.
- **Provisioning.** `steward provision --module` has one route, the module set's row. The backends that ran the departed packages' installers or setup scripts are deleted, with the 6.x roster they wrote and `--list-modules` read back. This is the retirement that DW-steward-165-3-2 waited for.
- **Registers.** The realization register, the pin policy, the SBOM gap list, the machine readiness list and the adoption register's two dashboard `Wired` cells follow. The studio's readiness row read whether the conda package was installed; it now reads whether the studio is wired.
- **Deferrals closed as moot.** DW-steward-164-6-5, DW-steward-165-3-2, DW-FU-15-3-2 and DW-steward-100-15-2. DW-FU-46-6 stays open: manticore still follows a floating branch.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| A test that reads `pixi.lock` fails while a bmad record comes from another channel | `src/shared/packages/pyforge-steward/tests/meta/test_bmad_packages_come_from_conda_forge.py:120` | the test file on the lock as it stood, before any other change | exit 1, `5 failed, 1 passed`: "10 bmad records come from another channel than conda-forge", the ten listed |
| The same test passes after | `pixi.toml:1000` the Guild's table and its comment; `pixi.lock` | the test file after the change | exit 0, `6 passed` |
| What the lock lost | `pixi.lock` | `pixi lock` with pixi 0.85.0 (`.pixi/envs/pyforge-guild/bin/pixi`), then a comparison of the two locks record by record | exit 0. 36 environments became 34 (`bmad-suite-full`, `bmad-ui`). The ten package records are gone and none is new. Six records kept their file and changed the `source=` label of a `purls` line: `lxml` on three platforms, `markupsafe` on two, `pynacl` on one |
| `pixi lock --check` exits 0 with the pinned pixi | `pixi.lock` | `.pixi/envs/pyforge-guild/bin/pixi lock --check` | exit 0 |
| `bmad-estate-check` exits 0 on the regenerated page | `docs/reference/bmad-estate-llms-full.md` | `pixi run --frozen -e pyforge-guild scribe catalog bmad-estate --write`, then `bmad-estate-check` | exit 0: "the catalog matches its sources" |
| `steward provision --list-modules` exits 0 | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1016` | `pixi run --frozen -e pyforge-guild pyforge steward provision --list-modules` | exit 0, nine modules, each `installed` |
| The lens file names no command the lock no longer carries | `_bmad/custom/bmad-review.toml:57` | `test_bmad_packages_come_from_conda_forge.py:173` and `:182`; before the change both fail | pass. The resolver that `bmad-review` runs returns the lens, and `bmad-override-check` exits 0 |
| No pixi task runs a departed command, and no table names a package the lock lacks | `pixi.toml` | `test_bmad_packages_come_from_conda_forge.py:143` and `:155`; before the change both fail, naming three tasks and thirteen pins | pass |
| `--module tea` keeps its route | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:323` | `pyforge steward provision --module tea`, and `--module manticore`, on this tree | exit 0, "row 'tea' is already provisioned (10 skill(s) ...); nothing was run"; exit 1, "has no row named 'manticore'", as before the change |
| No name reaches a retired installer | `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py:66` and `:80` | the two tests on the code before the change, then after | `6 failed`: each installer was called, for example `bmad-tea-install`, and the labs skill was copied; then pass |
| The other new or restated tests fail on the old tree | `test_provision_list_modules.py`, `test_provision_plugin.py`, `test_suite_wired_class_predicates.py`, `test_story_52_1_consume_sidecar.py`, `test_provision_install_class_playbook.py`, `test_catalog.py`, `tests/packaging/test_bmad_suite_full_feature.py` | the new test files over an archive of `9b45eee1` | the restated test of each file fails there; four further tests failed only because the archive left out files they read |
| The manticore readiness row | `docs/governance/machine-readiness.yaml:342` | `tests/meta/test_machine_readiness_data.py`; `pyforge steward suite pipeline-truth` on this machine | `35 passed`; the line the row looks for, `studio-module \| wired`, is printed |
| Steward's two suites | `src/shared/packages/pyforge-steward/tests/` | `pyforge-steward-test`; `pyforge-steward-live-test` | exit 0: 3022 passed, 3 skipped, and 33 passed. Exit 0: 2623 passed, 4 skipped, and 75 passed |
| The scripts' tests | `pixi.toml` | `scripts-lib-test`; then all of `tests/scripts` and `tests/packaging` in `pyforge-guild` | exit 0: 1754 passed, 3 skipped. The second run found one test red, a task that still named a deleted test file; the task is corrected and that file passes, 26 passed |
| The other named checks | `pixi.toml` | `lint-types`, `skill-lock-check`, `pin-policy-check`, `realization-register-check`, `sbom-gaps-check`, `llms-full-check`, `steward-share-tree-test` | exit 0 each |
| The detectors | `scripts/detectors.py` | `detectors-ci` on the committed tree | exit 1 on `spec-surface` and `docs-currency` alone; every other detector passes |

Not run: the lens itself, which needs a reviewing session; a render of the `bmad-tea-test-review` skill in its headless form; the suites of warden and atlas, whose environments are not installed in this worktree; the full `pr-preflight`.
