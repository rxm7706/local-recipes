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
| what the item says, as read on 2026-12-23 | the item's `evidence` | bmad-loop's public repository, read through `gh api`: `skills/bmod-bmad-loop/bmod.toml` on `main`; the commits of `main`; the releases | the record's `required_skills` names `bmad-build-auto` at 6.13.0 and its `version` is 0.13.2; `main` was at `1bb0c431`; the newest release is `v0.13.2`, published 2026-10-10 |
| the hold and the item go together | `tests/scripts/test_upstream_todos_check.py:482` | the test with the item; then with the list as `355704d1` holds it, which has no such item | passes; fails: "the module set holds bmad-loop with no module record, and no open item of docs/foundry/upstream-todos.yaml names bmad-code-org/bmad-loop as the repository that has to change" |
| where that test runs | `tests/scripts/test_upstream_todos_check.py:17` skips the module where `yaml` is missing | the file in the `pyforge-guild` environment and in `pyforge-ci` | `33 passed` in `pyforge-guild`; skipped whole in `pyforge-ci`, which has no `yaml` |
| the script suites | `pixi.toml:1537` `scripts-lib-test`; `pixi.toml:935` `pyforge-doctor-scripts-test` | `pixi run --frozen -e pyforge-guild scripts-lib-test`; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`, on the tree of `819fb5ef` with the stamps staged | the first: exit 0, 1754 passed, 3 skipped. The second: exit 1 on that tree, 1 failed: `tests/scripts/test_skill_tree_move.py`, whose fixture module set named no install id. With `install_ids` in that fixture: exit 0, 2636 passed, 134 skipped |
| the detectors | `pixi.toml:1808` `detectors-ci` | `pixi run --frozen -e pyforge-guild detectors-ci`, on the tree of `819fb5ef` with the stamps staged, and again after the pages below | exit 1 the first time, on `docs-currency` alone: seven pages list `src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py` or `docs/foundry/upstream-todos.yaml` under `sources:` and were dated before the change. Each was read against the change, none says anything the change makes untrue, and each is re-dated. Exit 0 after; `pyforge steward cutover plan --check` and scribe's meta tests exit 0 on the same tree |
| both steward suites | `pixi.toml:662` `pyforge-steward-test`; `pixi.toml:669` `pyforge-steward-live-test` | `pixi run --frozen -e pyforge-steward pyforge-steward-test`; `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`, on the same tree | exit 0 each: 3087 passed, 3 skipped, and 33 passed; 2614 passed, 4 skipped, and 75 passed |
| lint and types | `pixi.toml:1616` `lint-types` | `pixi run --frozen -e pyforge-guild lint-types`, on the same tree | exit 0 |
| the full gate | `pixi.toml:1896` `pr-preflight` | not run yet: held, with the push, until the other session's work has merged and this branch is refreshed from `main` (the Dream entry, Order) | none to report; no row here says the gate passed |

## Review

No independent review yet. It follows this commit, in sessions that did not build the Story.
