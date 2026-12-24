---
title: "172.3: the upstream to-do list names what bmad-loop must release"
ticket: 3
status: in-review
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
| this commit's tree | `pixi.toml:1616` `lint-types`; `pixi.toml:1808` `detectors-ci`; `pixi.toml:1413` `skill-lock-check`; `pixi.toml:1393` `pin-policy-check`; `pixi.toml:1385` `bmad-estate-check`; `pixi.toml:1389` `llms-full-check`; `pixi.toml:1876` `upstream-todos-check` | each with `pixi run --frozen -e pyforge-guild`, on the tree this commit holds, before it was committed; `pyforge steward cutover plan --check`; `pixi lock --check` with pixi 0.85.0; fourteen touched test files, one environment each | exit 0 each: `lint-types`, `detectors-ci`, `skill-lock-check`, `pin-policy-check`, `bmad-estate-check`, `llms-full-check`, `upstream-todos-check`, `pyforge steward cutover plan --check` and `pixi lock --check`. Ten steward test files: `470 passed`. Four script test files in `pyforge-guild`: `250 passed`. Scribe's meta tests, run beside them: exit 0 |
| the whole suites after the reviews' fixes | `pixi.toml:1537`, `:935`, `:662`, `:669` | not run on this commit's tree when it was committed | none to report |
| the full gate | `pixi.toml:1896` `pr-preflight` | not run: held, with the push, until the other session's work has merged and this branch is refreshed from `main` (the Dream entry, Order) | none to report; no row here says the gate passed |

## Review

2026-12-23, two independent reviewers on `355704d1..3dbcb4e5`, each a session that had not built the Story: one read the code and its tests, one the chain and the records.

- The code review did not cover this Story.
- The records review: PASS, with two minor findings. The item gave the build skill as the reason marshal's loop verbs are parked; the park names two reasons, and the item now says it is the second. One row cited no file and line; it does now.

