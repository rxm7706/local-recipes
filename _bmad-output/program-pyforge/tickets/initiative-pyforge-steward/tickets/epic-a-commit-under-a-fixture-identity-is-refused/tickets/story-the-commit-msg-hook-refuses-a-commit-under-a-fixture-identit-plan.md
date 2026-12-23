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
2026-12-23 and authored more than ten thousand commits made in the clone, its worktrees and its loop homes.
The path that wrote it closed the day it opened, and the stanza is gone. This Story adds the check that was
missing: `git commit` and `git merge` refuse a commit under a fixture's identity, and the refusal says where
git read the identity.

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
4. Hold the rule to the tree: one test reads each line where a tracked test names a git identity key, and
   the two lines under it, and fails on an address the hook would pass.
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

Status: built, in review (third round).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-212 — the rule | `scripts/commit_msg_hook.py:59` the reserved names; `:152` `is_fixture_email`: no domain, a reserved domain or a name under one, or a domain of one label | `pytest tests/scripts/test_commit_msg_hook.py` (`:198`, fifteen addresses; `:214`, seven that are not) | 63 passed |
| STEWRD-CAP-212 — the refusal | `scripts/commit_msg_hook.py:171` `_commit_identities` reads the author and the committer with `git var`; `:223` `main` judges them; `:233` exit 1 on either refusal | `tests/scripts/test_commit_msg_hook.py:218`, `:234`, `:254`; `:299` and `:342` git refuses the commit in a scratch repository | passed |
| STEWRD-REQ-79 — where git read it | `scripts/commit_msg_hook.py:183` `_where_git_read`: the role's own key, then `user.email`, each with its file and scope; a role's key that holds another address ends the search; else "no configuration key" and the four places it may be | `tests/scripts/test_commit_msg_hook.py:299` names `user.email` in `.git/config (local scope)`; `:329` names `author.email`; `:317` under `--author` and `:386` under a real `author.email` name no key; `:405` a value in angle brackets still names its key | passed |
| an identity git cannot resolve | `scripts/commit_msg_hook.py:171` leaves the role out | `tests/scripts/test_commit_msg_hook.py:361`: the script as shipped, in a scratch repository with `user.useConfigOnly` and no identity | reads no role, exits 0 |
| a name in another encoding | `scripts/commit_msg_hook.py:159` `_git_line` reads git's output with odd bytes replaced | `tests/scripts/test_commit_msg_hook.py:375`: `GIT_AUTHOR_NAME` holds the byte `0xF6` | both addresses read; a strict decode turns it red |
| the rule holds over the tree | `tests/scripts/test_commit_msg_hook.py:425` `_addresses_by_identity_keys`: each line where a test names a git identity key, and the two under it; `:467` runs it over the tracked test files | `:451`, ten ways of handing git an address, each read; `:455` an address away from a key is not; with `local` off the reserved list the tree test is red | passed; red, naming `fleet@test.local` at three files under `src/platform/tests/`. Outside the scan: an address in a constant defined elsewhere, or built at run time |
| red first, rule by rule | eleven changes to the script, one at a time: the check reverted in `main`; `local` not reserved; a strict decode; the trailing dot kept; no domain passing; the role's key ignored; a single label passing; the committer dropped; git's marks not stripped; a role's key falling through to `user.email`; an unresolved role reported | `pytest tests/scripts/test_commit_msg_hook.py` after each | 9, 2, 1, 1, 3, 2, 3, 3, 1, 1 and 1 failed; 63 passed with the script as committed |
| the hook's other caller | `tests/scripts/test_lint_types_gate.py:115`, `:125` set the identity they judge | `pytest tests/scripts/test_lint_types_gate.py` | passed |
| the installed hook | `.pre-commit-config.yaml:21`, hook `commit-msg-no-attribution` | in this worktree, at `5bd314fc`: `git commit --allow-empty -m "Probe the identity refusal" --author "t <t@example.com>"` | exit 1, the author's address named, `HEAD` unchanged; the commits of this Story, under the operator's identity, passed the same hook |
| what the hook does not always see | git runs `commit-msg` for `git commit` and `git merge`; the others only where they stop for a message | the Story's two reviews, in scratch repositories with `user.email=t@example.com` | `cherry-pick`, `revert`, `rebase` and `am` exit 0 and write the pair with no hook run; `cherry-pick --continue` after a conflict and a rebase `reword` run it; `merge --no-ff` and a plain commit are refused. The Dream entry, the epic's Boundaries and the capability's success text say so |
| the cause, measured | `scripts/pre_push_preflight.sh:145` unsets git's locator variables | a scratch repository with a pre-push hook, a linked worktree and a fixture of its own | pushed from the linked worktree, the hook's environment held `GIT_DIR=<clone>/.git/worktrees/linked` and the fixture's `git -C <fixture> config user.email` landed in the clone's `.git/config`; pushed from the plain checkout, it landed in the fixture |
| the cause, dated | the history before the 2026-12-20 reset | on the reset's mirror: `git log --all --author='<t@example.com>'`, and the local commits before the first of them | 10,337 commits; the first, `6352cc067e`, 2026-09-20 09:13:02, is the commit that added `scripts/pre_push_preflight.sh`; the last local commit before it, `47980590e4`, 08:40:36, carries the operator's identity |
| the clone today | the clone's `.git/config` holds no `[user]` stanza | `git config --show-origin --show-scope --get-all user.name`, after a full `pr-preflight` run outside a hook and after a push through the hook | one line, global scope |
| oracle map, ledger, id map | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:223`; `docs/foundry/capability-ledger.yaml:6632`; `docs/foundry/capability-id-map.yaml:2110` | steward's `meta/test_oracle_map.py`, `meta/test_cap_citations.py`, `meta/test_station_tests_trigger_map.py`, `meta/test_public_contract.py` | GATES_PLACEHOLDER |

## Review

2026-12-23, first round, an independent reviewer on `b1fd974c..2fc8a9d5`: FAIL, two major and nine minor findings, each checked on the tree before it was acted on.

- Major, the outcome overclaimed: `cherry-pick`, `revert`, `rebase` and `am` run no `commit-msg` hook. The texts now say what the hook sees and what it does not; a push-time check was weighed and left out (the epic's memlog).
- Major, a fixture address the hook passed: three platform tests hand git `fleet@test.local`. `.local` joins the reserved names, an address with no domain is refused, and a test holds the rule to the addresses the tracked tests write.
- Minor, fixed: the source named for `author.email`, `committer.email`, an amended or picked commit and a worktree's own value; a test that stubbed what it claimed to test; a fixture docstring that was not true of one test; a crash on a name that is not UTF-8; a wrong time in this table (06:35:50 for 08:40:36) and a count that matched a second address; `.pre-commit-config.yaml` missing from `surface`.
- Minor, answered: no quoted words of the operator ask for a refusing hook. The Dream entry now says the operator asked for the cause and took up the task, and that the hook is the design.

2026-12-23, second round, a second independent reviewer on `b1fd974c..e933ae2e`: FAIL. Eight first-round findings closed; one text still overclaimed, and two rows waited on the gate.

- Blockers, both housekeeping the first fix had not reached: the script changed after its stamp, and the roadmap carried the capability's first wording. Stamped and regenerated.
- Major: the scan missed nine ways a test hands git an address (a keyword argument, an assignment, `--author`, a value on the next line, a shell string among them), so "every address" was false. The scan now reads each line that names an identity key and the two under it, a test feeds it ten forms, and the texts say what is outside it.
- Minor, fixed: the source named when a value carries marks git strips, when the role's own key holds another address, and when git guessed the address; a second test that ran `main` under the machine's identity; "no hook" said of commands that run it where they stop for a message; a comment that called `.local` addresses nobody's; the scan failing on a test deleted in the working tree; "every commit" said of months in which some commits carry the operator's identity.
