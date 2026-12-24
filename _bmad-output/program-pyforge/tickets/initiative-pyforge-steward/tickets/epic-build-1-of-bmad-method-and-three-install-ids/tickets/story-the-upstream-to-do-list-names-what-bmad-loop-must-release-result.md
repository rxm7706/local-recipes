---
title: "172.3: the upstream to-do list names what bmad-loop must release"
ticket: 3
status: done
interactive: false
review: none
---

# 172.3 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-167 — the item | `docs/foundry/upstream-todos.yaml:345`: `fix_kind: source`, `state: proposed`, target `bmad-code-org/bmad-loop` | `pixi run --frozen -e pyforge-guild upstream-todos-check` | exit 0; the list holds 16 items |
| what the item says, as read on 2026-12-23 | `docs/foundry/upstream-todos.yaml:349` the record and what it requires; `:350` its version and the last release | bmad-loop's public repository, read through `gh api`: `skills/bmod-bmad-loop/bmod.toml` on `main`; the commits of `main`; the releases | the record's `required_skills` names `bmad-build-auto` at 6.13.0 and its `version` is 0.13.2; `main` was at `1bb0c431`; the newest release is `v0.13.2`, published 2026-10-10 |
| the hold and the item go together | `tests/scripts/test_upstream_todos_check.py:482` | the test with the item; then with the list as `355704d1` holds it, which has no such item | passes; fails: "the module set holds bmad-loop with no module record, and no open item of docs/foundry/upstream-todos.yaml names bmad-code-org/bmad-loop as the repository that has to change" |
| where that test runs | `tests/scripts/test_upstream_todos_check.py:17` skips the module where `yaml` is missing | the file in the `pyforge-guild` environment and in `pyforge-ci` | `33 passed` in `pyforge-guild`; skipped whole in `pyforge-ci`, which has no `yaml` |
| the first tree's suites | `pixi.toml:1537` `scripts-lib-test`; `pixi.toml:935` `pyforge-doctor-scripts-test`; `pixi.toml:662` `pyforge-steward-test`; `pixi.toml:669` `pyforge-steward-live-test`; `pixi.toml:1616` `lint-types` | each task with `pixi run --frozen` in its own environment, on the tree of `819fb5ef` with the stamps staged | `scripts-lib-test` exit 0, 1754 passed, 3 skipped. `pyforge-doctor-scripts-test` exit 1, 1 failed: `tests/scripts/test_skill_tree_move.py`, whose fixture module set named no install id; with `install_ids` in that fixture, exit 0, 2636 passed, 134 skipped. `pyforge-steward-test` exit 0: 3087 passed, 3 skipped, and 33 passed. `pyforge-steward-live-test` exit 0: 2614 passed, 4 skipped, and 75 passed. `lint-types` exit 0 |
| the first tree's detectors | `pixi.toml:1808` `detectors-ci` | `pixi run --frozen -e pyforge-guild detectors-ci`, on the same tree; then `docs-currency` alone after each of the next two commits | exit 1 on `docs-currency` alone: seven pages list `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py` or `docs/foundry/upstream-todos.yaml` under `sources:` and were dated before the change. Each was read against the change and re-dated; `detectors-ci` exit 0 on the tree that became `d8d4c8cc`. After that commit `docs-currency` exited 2 on an eighth page, `docs/how-to/air-gapped-mirror-setup.md`, which lists a re-dated page; re-dated in `3dbcb4e5`, where `docs-currency` exited 0 |
| the tree of `35fd7537`, clean | the same tasks, and `pixi.toml:1413` `skill-lock-check`, `pixi.toml:1393` `pin-policy-check`, `pixi.toml:1385` `bmad-estate-check`, `pixi.toml:1389` `llms-full-check`, `pixi.toml:1876` `upstream-todos-check` | the whole tasks on the commit, clean tree; the five checks, `pyforge steward cutover plan --check` and `pixi lock --check` on its working tree before it was committed | exit 0 each. `scripts-lib-test`: 1754 passed, 3 skipped. `pyforge-doctor-scripts-test`: 2637 passed, 134 skipped. `pyforge-steward-test`: 3089 passed, 3 skipped, and 33 passed. `pyforge-steward-live-test`: 2625 passed, 4 skipped, and 75 passed. `lint-types`, `detectors-ci` and scribe's meta tests exit 0; `docs-currency` exit 0 after the commit |
| the tree of `405b454e` | `pixi.toml:1616`, `:1808`, `:1413`, `:1393`, `:1385`, `:1389`, `:1876`, `:1537`, `:935`, `:662`, `:669` | before the commit, its result files apart: the two tasks and five checks with `pixi run --frozen -e pyforge-guild`, `pyforge steward cutover plan --check`, `pixi lock --check` with pixi 0.85.0, and fourteen test files, nine that this branch changes and five that read what it changes. On the commit, clean tree: `lint-types`, `detectors-ci` and the four whole suites | exit 0 each. The fourteen files: ten of steward's, `482 passed`; four of the scripts', `250 passed`. `scripts-lib-test`: 1754 passed, 3 skipped. `pyforge-doctor-scripts-test`: 2637 passed, 134 skipped. `pyforge-steward-test`: 3093 passed, 3 skipped, and 33 passed. `pyforge-steward-live-test`: 2633 passed, 4 skipped, and 75 passed. Scribe's meta tests exit 0 |
| merged with `main` | `66e5c4ac`, the merge of `0f6ed87e` (pull requests 16 and 17) into this branch | `git merge-tree` before the merge; on the merged tree before its commit, `lint-types`, `detectors-ci`, the five checks, `pyforge steward cutover plan --check`, `pixi lock --check` and the fourteen files, and no whole suite; `docs-currency` and the spec-surface check after the commit | seven files conflicted: four initiative memlogs, kept as main's lines and then this branch's; the spec-surface baseline, taken as main's; the pixi tasks page and the roadmap, regenerated. `id-mint-collision` passes: this branch adds seven ids over `main` and none collides. `detectors-ci` exited 1 on `docs-currency` alone, which did not yet find two sources of main's new page in the history of an uncommitted merge; `docs-currency` exit 0 after the commit, the spec-surface check exit 0. Every other check exit 0; the fourteen files `482 passed` and `250 passed`; `pixi lock --check` exit 0 and `environment.yaml` equal to its export on the merged `pixi.toml` |
| this commit's working tree, these result files apart | `pixi.toml:1616` `lint-types`; `pixi.toml:1808` `detectors-ci` | the two tasks; three steward test files (`test_provision_module.py`, `test_upgrade_apply.py`, `test_skill_writers_keep_one_tree.py`) | exit 0 each: `lint-types` and `detectors-ci`. The three files: `247 passed`. The whole suites were not run on this tree |
| the full gate | `pixi.toml:1896` `pr-preflight` | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4`, on `6d609217`, clean tree, after the merge of `main` | exit 0; 53 of 53 lanes ran; the receipt is posted on `6d609217a5fa`. The commit that adds this line is gated again before it is pushed, and no row here can name that commit |

## Review

2026-12-23, two independent reviewers on `355704d1..3dbcb4e5`, each a session that had not built the Story: one read the code and its tests, one the chain and the records.

- The code review did not cover this Story.
- The records review: PASS. Minor: the item gave the build skill as the reason marshal's loop verbs are parked, and the park names two reasons, of which the item now says it is the second; one row cited no file and line, and does now; the detectors row left out the second red and the eighth page, and says them now.

2026-12-23, a third independent reviewer on `35fd7537`, the commit that answered the first two.

- PASS. Minor, on this file: this section had counted the records review's findings and left one out; a row said "fourteen touched test files" of fourteen files of which the branch changes nine. Both are corrected above.

2026-12-23, a fourth independent reviewer on `405b454e`.

- PASS for this Story.

2026-12-23, a fifth independent reviewer on `6d609217` and on the merge of `main`, `66e5c4ac`.

- The merge: PASS. This Story: PASS. Minor, on this file: the merge's row did not say that no whole suite ran on the merged tree; it says so now.

Marked `done` through `tickets.py mark` on 2026-12-24, on the operator's word of 2026-12-23: "mark stories done, push and open the PR when green".
