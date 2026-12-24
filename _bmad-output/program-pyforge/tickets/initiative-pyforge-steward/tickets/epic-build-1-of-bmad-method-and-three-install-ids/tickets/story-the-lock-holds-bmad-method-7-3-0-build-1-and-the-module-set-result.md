---
title: "172.1: the lock holds bmad-method 7.3.0 build 1, and the module set names the locked records"
ticket: 1
status: in-review
interactive: false
review: none
---

# 172.1 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-REQ-80 — the lock | `pixi.lock:93`, and the record of each other environment and platform: `bmad-method-7.3.0-hb68f8a3_1` on linux-64 and osx-arm64-min, `bmad-method-7.3.0-h3ae0c29_1` on win-64 | `pixi lock --check` with the pinned pixi, 0.85.0 (`.pixi/envs/pyforge-guild/bin/pixi`) | exit 0 |
| how the lock moved | `pixi.toml:58` and `pixi.toml:2426` read `>=7.3.0,<8`, as before | both sites set to `{ version = ">=7.3.0,<8", build-number = ">=1" }` and `pixi lock`; both sites put back and `pixi lock` again; each with pixi 0.85.0 | the first run moved the records; the second printed "Lock-file was already up-to-date"; `git diff --stat -- pixi.toml` is empty |
| what moved | `pixi.lock` | the lock at `355704d1` and at `819fb5ef`, each environment's records compared | 15 of 36 environments changed, the 15 that carry `bmad-method`. Removed: the two build-0 records, on 36 environment and platform pairs. Added: the two build-1 records on the same pairs; `git` 2.56.1 on 13 pairs of 8 environments (`bmad-suite-full`, `build`, `gcloud`, `grayskull`, `linux`, `local-recipes`, `vuln-db`, `win`), with `perl`, `pcre2`, `libxcrypt`, `libintl`, `libcurl`, `libpsl` and `libssh2` where an environment lacked them. `bmad-method` is the only package whose record was both removed and added |
| STEWRD-REQ-80 — the floor is held | `src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py:48` `BUILD_FLOOR`; `:112` `_locked_records`; `:186` the test | the pin test file, on the lock at build 0 | `1 failed, 4 passed`: "the lock holds bmad-method below 7.3.0 build 1 (STEWRD-REQ-80): ['bmad-method-7.3.0-h1f5b060_0', 'bmad-method-7.3.0-h3ae0c29_0']" |
| STEWRD-REQ-80 — the table names the lock's records | `docs/governance/bmad-module-set.toml:35` `carried_by`; `:36` `records`; `src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py:193` the test | the pin test file after the lock moved and before the table changed; then with the table changed | `1 failed, 4 passed`: the table names the two build-0 records and the lock holds the two build-1 records; then `5 passed` |
| the export | `environment.yaml` | `pixi project export conda-environment -e build` with pixi 0.85.0, compared with the file | equal |
| the catalogs and checks | `pixi.toml:1413` `skill-lock-check`; `pin-policy-check`, `bmad-estate-check`, `llms-full-check` | `pixi run --frozen -e pyforge-guild <task>`, each | exit 0 each |
| the installed package | `.pixi/envs/pyforge-guild/bin/bmad-install-all`, there once the environment followed the lock | `bmad-install-all --dry-run -t claude-code,devin,universal` | prints the `bmad-method install` command and "dry run, nothing executed" |
| the script suites | `pixi.toml:1537` `scripts-lib-test`; `pixi.toml:935` `pyforge-doctor-scripts-test` | `pixi run --frozen -e pyforge-guild scripts-lib-test`; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`, on the tree of `819fb5ef` with the stamps staged | the first: exit 0, 1754 passed, 3 skipped. The second: exit 1 on that tree, 1 failed: `tests/scripts/test_skill_tree_move.py`, whose fixture module set named no install id. With `install_ids` in that fixture: exit 0, 2636 passed, 134 skipped |
| the detectors | `pixi.toml:1808` `detectors-ci` | `pixi run --frozen -e pyforge-guild detectors-ci`, on the tree of `819fb5ef` with the stamps staged, and again after the pages below | exit 1 the first time, on `docs-currency` alone: seven pages list `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py` or `docs/foundry/upstream-todos.yaml` under `sources:` and were dated before the change. Each was read against the change, none says anything the change makes untrue, and each is re-dated. Exit 0 after; `pyforge steward cutover plan --check` and scribe's meta tests exit 0 on the same tree |
| both steward suites | `pixi.toml:662` `pyforge-steward-test`; `pixi.toml:669` `pyforge-steward-live-test` | `pixi run --frozen -e pyforge-steward pyforge-steward-test`; `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`, on the same tree | exit 0 each: 3087 passed, 3 skipped, and 33 passed; 2614 passed, 4 skipped, and 75 passed |
| lint and types | `pixi.toml:1616` `lint-types` | `pixi run --frozen -e pyforge-guild lint-types`, on the same tree | exit 0 |
| the full gate | `pixi.toml:1896` `pr-preflight` | not run yet: held, with the push, until the other session's work has merged and this branch is refreshed from `main` (the Dream entry, Order) | none to report; no row here says the gate passed |

## Review

No independent review yet. It follows this commit, in sessions that did not build the Story.
