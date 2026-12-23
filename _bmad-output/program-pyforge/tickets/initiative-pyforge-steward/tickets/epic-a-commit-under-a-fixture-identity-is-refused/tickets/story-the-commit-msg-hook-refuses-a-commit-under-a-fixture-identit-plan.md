---
title: "171.1: the commit-msg hook refuses a commit under a fixture identity"
type: bugfix
ticket: 1
created: '2026-12-23'
status: in-review
story: 171-1-the-commit-msg-hook-refuses-a-commit-under-a-fixture-identity
spec: spec-pyforge-steward
difficulty: low
covers: [STEWRD-CAP-212, STEWRD-REQ-79]
surface: ["scripts/commit_msg_hook.py", "tests/scripts/test_commit_msg_hook.py", ".pre-commit-config.yaml", "scripts/.spec-surface-baseline.json", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 171.1 plan

## Intent

A test fixture's identity, `t` and `t@example.com`, sat in the clone's own `.git/config` from 2026-09-20 to
2026-12-23 and authored every commit made in the clone, its worktrees and its loop homes. The path that wrote
it closed the day it opened, and the stanza is gone. This Story adds the check that was missing: a commit
under a fixture's identity is refused when it is made, and the refusal says where git read the identity.

## Tasks

1. Write the hook's tests first and run them red: an address with no domain, or in a reserved or
   single-label one, is a fixture's and any other is not; `main()` refuses on the author, on the committer
   alone, and beside a message refusal; and git itself refuses a commit in a scratch repository whose hook
   is the script, under the pair in its config, under `--author`, under `author.email` and under an address
   with no domain. An identity git cannot resolve, and a name in another encoding, reach the script as
   shipped in a scratch repository.
2. Add the check to `scripts/commit_msg_hook.py`, stdlib only: read the author and the committer with
   `git var`, judge each email, and name the configuration key, file and scope the address came from, or
   say that no key holds it.
3. Show the tests fail with the check reverted, and that each rule of the check has a test that fails
   without it.
4. Hold the rule to the tree: one test scans the tracked tests for every address they hand git and fails
   on one the hook would pass.
5. Refuse a commit in this worktree through the installed hook, and make one under the operator's identity.
6. Add the oracle-map row, the ledger and id-map rows, regenerate the TEA matrix and the roadmap, and stamp
   the governing Spec scoped.

## Verification

- `pixi run -e pyforge-ci pyforge-doctor-scripts-test`
- `pixi run -e pyforge-steward pyforge-steward-test`
- `pixi run -e pyforge-steward pyforge-steward-live-test`
- `pixi run -e pyforge-guild lint-types`
- `pixi run -e pyforge-guild detectors-ci`
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`

## Result

Status: built, in review (second round).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-212 — the rule | `scripts/commit_msg_hook.py:57` the reserved names; `:148` `is_fixture_email`: no domain, a reserved domain or a name under one, or a domain of one label | `pytest tests/scripts/test_commit_msg_hook.py` (`:198`, fifteen addresses; `:214`, seven that are not) | 50 passed |
| STEWRD-CAP-212 — the refusal | `scripts/commit_msg_hook.py:167` `_commit_identities` reads the author and the committer with `git var`; `:213` `main` judges them; `:222` exit 1 on either refusal | `tests/scripts/test_commit_msg_hook.py:218`, `:234`, `:254`; `:299` and `:342` git refuses the commit in a scratch repository | passed |
| STEWRD-REQ-79 — where git read it | `scripts/commit_msg_hook.py:179` `_where_git_read`: `author.email` or `committer.email`, then `user.email`, each with its file and scope; else "no configuration key" | `tests/scripts/test_commit_msg_hook.py:299` names `user.email` in `.git/config (local scope)`; `:329` names `author.email`; `:317` under `--author` names no key | passed |
| an identity git cannot resolve | `scripts/commit_msg_hook.py:167` leaves the role out | `tests/scripts/test_commit_msg_hook.py:361`: the script as shipped, in a scratch repository with `user.useConfigOnly` and no identity | reads no role, exits 0 |
| a name in another encoding | `scripts/commit_msg_hook.py:155` `_git_line` reads git's output with odd bytes replaced | `tests/scripts/test_commit_msg_hook.py:375`: `GIT_AUTHOR_NAME` holds the byte `0xF6` | both addresses read; a strict decode turns it red |
| the rule holds over the tree | `tests/scripts/test_commit_msg_hook.py:402` scans the tracked tests for every address handed to git | the same pytest run; with `local` off the reserved list | passed; red, naming `fleet@test.local` at three files under `src/platform/tests/` |
| red first, rule by rule | nine changes to the script, one at a time: the check reverted in `main`; `local` not reserved; a strict decode; the trailing dot kept; no domain passing; the role's key ignored; a single label passing; the committer dropped; an unresolved role reported | `pytest tests/scripts/test_commit_msg_hook.py` after each | 7, 2, 1, 1, 3, 1, 3, 2 and 1 failed; 50 passed with the script as committed |
| the installed hook | `.pre-commit-config.yaml:21`, hook `commit-msg-no-attribution` | in the first worktree, at `5bd314fc`: `git commit --allow-empty -m "Probe the identity refusal" --author "t <t@example.com>"` | exit 1, the author's address named, `HEAD` unchanged; the commits of this Story, under the operator's identity, passed the same hook |
| what the hook does not see | git runs `commit-msg` for `git commit` and `git merge` only | the Story's review, in a scratch repository with `user.email=t@example.com`: `cherry-pick`, `revert`, `rebase`, `am` | each exits 0 and writes the pair with no hook run; `merge --no-ff` and a plain commit are refused. The Dream entry, the epic's Boundaries and the capability's success text say so |
| the cause, measured | `scripts/pre_push_preflight.sh:145` unsets git's locator variables | a scratch repository with a pre-push hook, a linked worktree and a fixture of its own | pushed from the linked worktree, the hook's environment held `GIT_DIR=<clone>/.git/worktrees/linked` and the fixture's `git -C <fixture> config user.email` landed in the clone's `.git/config`; pushed from the plain checkout, it landed in the fixture |
| the cause, dated | the history before the 2026-12-20 reset | on the reset's mirror: `git log --all --author='<t@example.com>'`, and the local commits before the first of them | 10,337 commits; the first, `6352cc067e`, 2026-09-20 09:13:02, is the commit that added `scripts/pre_push_preflight.sh`; the last local commit before it, `47980590e4`, 08:40:36, carries the operator's identity |
| the clone today | the clone's `.git/config` holds no `[user]` stanza | `git config --show-origin --show-scope --get-all user.name`, after a full `pr-preflight` run outside a hook and after a push through the hook | one line, global scope |
| oracle map, ledger, id map | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:223`; `docs/foundry/capability-ledger.yaml:6632`; `docs/foundry/capability-id-map.yaml:2110` | `pytest` on steward's `meta/test_oracle_map.py`, `meta/test_cap_citations.py`, `meta/test_station_tests_trigger_map.py`, `meta/test_public_contract.py` | 138 passed at `2fc8a9d5`; rerun with the suites below |

## Review

2026-12-23, first round, an independent reviewer on `b1fd974c..2fc8a9d5`: FAIL, two major and nine minor findings, each checked on the tree before it was acted on.

- Major, the outcome overclaimed: `cherry-pick`, `revert`, `rebase` and `am` run no `commit-msg` hook. The texts now say what the hook sees and what it does not; a push-time check was weighed and left out (the epic's memlog).
- Major, a fixture address the hook passed: three platform tests hand git `fleet@test.local`. `.local` joins the reserved names, an address with no domain is refused, and a test now holds the rule to every address the tracked tests write.
- Minor, fixed: the source named for `author.email`, `committer.email`, an amended or picked commit and a worktree's own value; a test that stubbed what it claimed to test; a fixture docstring that was not true of one test; a crash on a name that is not UTF-8; a wrong time in this table (06:35:50 for 08:40:36) and a count that matched a second address; `.pre-commit-config.yaml` missing from `surface`.
- Minor, answered: no quoted words of the operator ask for a refusing hook. The Dream entry now says the operator asked for the cause and took up the task, and that the hook is the design.
