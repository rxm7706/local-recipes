---
title: "172.2: the Skills CLI is given the module set's install ids"
ticket: 2
status: in-review
interactive: false
review: none
---

# 172.2 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-213 — the module set | `docs/governance/bmad-module-set.toml:17` `harnesses`, the seven names; `:22` `install_ids`, the three ids | `pixi run --frozen -e pyforge-guild skill-lock-check` | exit 0 |
| STEWRD-CAP-213 — the three ids are a closed list | `scripts/skill_lock_check.py:91` `INSTALL_IDS`; `:278` `_check_install_ids`; `:736` the call | `tests/scripts/test_skill_lock_check.py:517`, seven cases: no key, an empty list, two ids, four, a harness name where `universal` belongs, the seven names, one id twice | before the rule: `7 failed, 2 passed, 153 deselected`. With the rule and before the module set had the key, the live-tree test failed on "`install_ids` is None". With both: `163 passed` |
| STEWRD-REQ-81 — the BMAD apply | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:734` reads `install_ids`; `:1524` refuses a module set with none; `:1588` the add form; `:1595` the remove form; `:1617` the restore form | `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py:98`, `:322`, `:336` (add and restore), `:361` | with the tests changed first: `6 failed, 52 passed`. With the code: `58 passed` |
| STEWRD-REQ-81 — module provisioning | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1662` the record's field; `:1715` the read; `:1872` the command steward prints; `:2170` refuses a module set with no install id; `:2173` an id that starts with a dash; `:2203` the call | `src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py:1144`, `:1301`, `:1689` (an empty list, no key), `:1939`, `:1964`; `src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py:474` | with the tests changed first, three files: `7 failed, 170 passed`. With the code, those and the apply's: `235 passed` |
| the ids lay the three folders | `tests/scripts/test_skill_lock_check.py:1211` reads `agents.json` of the `bmad-method` package in the environment that runs it | the test; then with `install_ids` cut to `claude-code` and `universal`; then with `windsurf` for `universal` | passes; fails, two folders for three; fails, `.windsurf/skills` is none of the three |
| a restore changes nothing | `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1617` | on a scratch clone of this branch at `819fb5ef`: `pyforge steward upgrade bmad-core --apply --restore --repo-root <clone> --json`, with this worktree's `pyforge-guild` environment | the step `skills-cli restore` ran `install --frozen-lockfile -a claude-code devin universal`, ok; `setup`, `override-check`, `skill-forge` ("nothing to lay") and `lock-check` ("the lock, the module set and the folders agree") ok; `zero_diff: true`, trap 12, exit 1, which is the apply's answer to an install that changes nothing; `git status --short` in the clone printed nothing |
| the help and the how-to | `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py:1674`; `docs/how-to/upgrade-bmad-core.md:97` | read | each names the install ids where it named seven harnesses |
| oracle map, ledger, id map | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:224`; `docs/foundry/capability-ledger.yaml:6646`; `docs/foundry/capability-id-map.yaml:2119` | steward's `meta/test_oracle_map.py`, in the run of seven touched test files; `scripts/bmad_v7_fold.py --append-row STEWRD-CAP-213` | `262 passed`; the fold wrote the id-map row, exit 0 |
| the script suites | `pixi.toml:1537` `scripts-lib-test`; `pixi.toml:935` `pyforge-doctor-scripts-test` | `pixi run --frozen -e pyforge-guild scripts-lib-test`; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`, on the tree of `819fb5ef` with the stamps staged | the first: exit 0, 1754 passed, 3 skipped. The second: exit 1 on that tree, 1 failed: `tests/scripts/test_skill_tree_move.py`, whose fixture module set named no install id. With `install_ids` in that fixture: exit 0, 2636 passed, 134 skipped |
| the detectors | `pixi.toml:1808` `detectors-ci` | `pixi run --frozen -e pyforge-guild detectors-ci`, on the tree of `819fb5ef` with the stamps staged, and again after the pages below | exit 1 the first time, on `docs-currency` alone: seven pages list `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py` or `docs/foundry/upstream-todos.yaml` under `sources:` and were dated before the change. Each was read against the change, none says anything the change makes untrue, and each is re-dated. Exit 0 after; `pyforge steward cutover plan --check` and scribe's meta tests exit 0 on the same tree |
| both steward suites | `pixi.toml:662` `pyforge-steward-test`; `pixi.toml:669` `pyforge-steward-live-test` | `pixi run --frozen -e pyforge-steward pyforge-steward-test`; `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`, on the same tree | exit 0 each: 3087 passed, 3 skipped, and 33 passed; 2614 passed, 4 skipped, and 75 passed |
| lint and types | `pixi.toml:1616` `lint-types` | `pixi run --frozen -e pyforge-guild lint-types`, on the same tree | exit 0 |
| the full gate | `pixi.toml:1896` `pr-preflight` | not run yet: held, with the push, until the other session's work has merged and this branch is refreshed from `main` (the Dream entry, Order) | none to report; no row here says the gate passed |

## Review

No independent review yet. It follows this commit, in sessions that did not build the Story.
