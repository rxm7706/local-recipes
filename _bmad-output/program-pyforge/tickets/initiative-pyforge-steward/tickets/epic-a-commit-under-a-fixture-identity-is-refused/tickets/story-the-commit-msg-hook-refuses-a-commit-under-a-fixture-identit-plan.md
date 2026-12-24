---
title: "171.1: the commit-msg hook refuses a commit under a fixture identity"
type: bugfix
ticket: 1
created: '2026-12-23'
status: done
story: 171-1-the-commit-msg-hook-refuses-a-commit-under-a-fixture-identity
spec: spec-pyforge-steward
difficulty: low
covers: [STEWRD-CAP-212, STEWRD-REQ-79]
surface: ["scripts/commit_msg_hook.py", "tests/scripts/test_commit_msg_hook.py", "tests/scripts/test_lint_types_gate.py", ".pre-commit-config.yaml", "scripts/.spec-surface-baseline.json", "scripts/.cap-citation-baseline.json", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 171.1 plan

## Intent

A test fixture's identity, `t` and `t@example.com`, sat in the clone's own `.git/config` from 2026-09-20 to
2026-12-23 and authored more than ten thousand commits. The path that wrote it closed the day it opened, and
the stanza is gone. This Story adds the check that was missing: `git commit`, and a merge that makes a commit,
refuse a commit under a fixture's identity, and the refusal lists each configuration key that sets an email,
as git reports it.

## Tasks

1. Write the hook's tests first and run them red: an address with no domain, or in a reserved or
   single-label one, is a fixture's and any other is not; `main()` refuses on the author, on the committer
   alone, and beside a message refusal; and git itself refuses a commit in a scratch repository whose hook
   is the script, under the pair in its config, under `--author`, under `author.email` and under an address
   with no domain. An identity git cannot resolve, and a name in another encoding, reach the script as
   shipped in a scratch repository.
2. Add the check to `scripts/commit_msg_hook.py`, stdlib only: read the author and the committer with
   `git var`, judge each email, and print git's own listing of each configuration key that sets an email,
   with its scope and file. The hook does not say which key gave the address.
3. Show the tests fail with the check reverted, and that each rule of the check has a test that fails
   without it.
4. Hold the rule to the tree with a net: one test reads each line where a tracked test names a git identity
   key, and the two lines under it, and fails on an address the hook would pass.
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

Status: done. Seven review rounds; the seventh passed.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-212 — the rule | `scripts/commit_msg_hook.py:62` the reserved names; `:153` `is_fixture_email`: no domain, a reserved domain or a name under one, or a domain of one label | `pytest tests/scripts/test_commit_msg_hook.py` (`:198`, fifteen addresses; `:214`, seven that are not) | 80 passed |
| STEWRD-CAP-212 — the refusal | `scripts/commit_msg_hook.py:171` `_commit_identities` reads the author and the committer with `git var`; `:217` `main` judges them; `:234` exit 1 on either refusal | `tests/scripts/test_commit_msg_hook.py:218`, `:234`, `:256`; `:301`, `:335`, `:382` and `:414` git refuses the commit in a scratch repository | passed |
| STEWRD-REQ-79 — each key that sets an email | `scripts/commit_msg_hook.py:183` `_email_keys`: git's own listing of `user.email`, `author.email` and `committer.email`, one line a key with its scope and file, read without `GIT_CONFIG`; `:222` `main` prints it, or that no key sets an email | `tests/scripts/test_commit_msg_hook.py:301` lists `user.email` of `.git/config`, scope `local`; `:320` under `--author` lists the key that did not set the address, and the hint names `--reset-author`; `:346` lists four keys of two files and two scopes; `:367` lists the repository's key though `GIT_CONFIG` names another file; `:394` a value holding a line tabulation stays one line; `:399` with no key says so | passed |
| an identity git cannot resolve | `scripts/commit_msg_hook.py:171` leaves the role out | `tests/scripts/test_commit_msg_hook.py:434`: the script as shipped, in a scratch repository with `user.useConfigOnly` and no identity | reads no role, exits 0 |
| a name git holds oddly | `scripts/commit_msg_hook.py:160` `_git_line` decodes git's bytes itself, odd ones replaced, with no line breaks made of carriage returns | `tests/scripts/test_commit_msg_hook.py:448`: `GIT_AUTHOR_NAME` holds the byte `0xF6`; `:335`: `user.name` holds a carriage return | both addresses read, and the commit refused; a strict decode, and a read as text, each turn one red |
| a net over the tree | `tests/scripts/test_commit_msg_hook.py:471` `_addresses_by_identity_keys`: each line where a test names a git identity key, and the two under it; `:513` which files are tests; `:539` runs it over the tracked test files and requires sites under `tests/`, `src/` and `.agents/` | `:500` thirteen ways of handing git an address, each read; `:504` an underscore in a label; `:508` an address away from a key is not read; `:535` ten paths; with `local` off the reserved list the tree test is red | passed; red, naming `fleet@test.local` at three files under `src/platform/tests/`. A net and not a proof: an address handed to git in a way the scan does not read passes unseen |
| red first, rule by rule | nineteen changes to `scripts/commit_msg_hook.py`, one at a time: the check reverted in `main` (`:217`); `local` not reserved (`:62`); a strict decode, git's output read as text (`:160`); the hint's `--reset-author` gone (`:231`); the trailing dot kept, no domain passing, a single label passing (`:153`); the committer dropped, an unresolved role reported (`:171`); no key listed, only `user.email` listed, `committer.email` not listed, the scope and file not asked for (`:183`); the listing not printed (`:222`); `GIT_CONFIG` kept, a value split at every line boundary (`:183`); an empty address unread (`:64`); the no-key line printed beside a listing (`:222`) | `pytest tests/scripts/test_commit_msg_hook.py` after each | 11, 2, 1, 1, 1, 1, 4, 3, 4, 1, 7, 1, 1, 6, 7, 1, 1, 1 and 3 failed; 80 passed with the script as committed |
| the hook's other caller | `tests/scripts/test_lint_types_gate.py:119`, `:130` set the identity they judge | `pytest tests/scripts/test_lint_types_gate.py` | 56 passed |
| the installed hook | `.pre-commit-config.yaml:21`, hook `commit-msg-no-attribution` | in this worktree, at `5bd314fc`, with the hook's first build: `git commit --allow-empty -m "Probe the identity refusal" --author "t <t@example.com>"` | exit 1, the author's address named, `HEAD` unchanged; the commits of this Story, under the operator's identity, passed the same hook |
| what the hook does not always see | `scripts/commit_msg_hook.py:27` says it: git runs the hook when `git commit` makes a commit and when `git merge` makes a merge commit, unless `--no-verify` is given | the Story's reviews, with a logging `commit-msg` hook in scratch repositories, `user.email=t@example.com`, git 2.53.0 and 2.56.1 | a plain `cherry-pick`, `revert`, `rebase` and `am` each exit 0 and write the pair with no hook run; so do `cherry-pick -e`, a rebase squash and `rebase --continue` after a conflict; a fast-forward and a squash merge make no merge commit and run none; `merge --no-ff` and a plain commit are refused. No rule about those commands is stated beyond "can make a commit without it" |
| the cause, measured | `scripts/pre_push_preflight.sh:145` unsets git's locator variables | a scratch repository with a pre-push hook, a linked worktree and a fixture of its own | pushed from the linked worktree, the hook's environment held `GIT_DIR=<clone>/.git/worktrees/linked` and the fixture's `git -C <fixture> config user.email` landed in the clone's `.git/config`; pushed from the plain checkout, it landed in the fixture |
| the cause, dated | `scripts/pre_push_preflight.sh:144` names the first live run, 2026-09-20 | on the mirror of the history before the 2026-12-20 reset: `git log --all --author='<t@example.com>'`, and the local commits before the first of them | 10,337 commits; the first, `6352cc067e`, 2026-09-20 09:13:02, is the commit that added `scripts/pre_push_preflight.sh`; the last local commit before it, `47980590e4`, 08:40:36, carries the operator's identity |
| the clone today | `scripts/pre_push_preflight.sh:145` keeps a hook-run suite from writing the clone's `.git/config`, which is the machine's and no tracked file | `git config --show-origin --show-scope --get-all user.name`, after each full `pr-preflight` of this Story and after a push through the hook | one line, global scope |
| oracle map, ledger, id map | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:223`; `docs/foundry/capability-ledger.yaml:6638`; `docs/foundry/capability-id-map.yaml:2110` | steward's `meta/test_oracle_map.py`, `meta/test_cap_citations.py`, `meta/test_station_tests_trigger_map.py`, `meta/test_public_contract.py`, in `pyforge-steward-live-test` | exit 0 at `cc5673fc` |
| the scripts suites | `pixi.toml:935` `pyforge-doctor-scripts-test`; `pixi.toml:1537` `scripts-lib-test` | `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`; `pixi run --frozen -e pyforge-guild scripts-lib-test`, on the tree committed as `cc5673fc` | exit 0, 2629 passed and 134 skipped; exit 0, 1753 passed and 3 skipped |
| both steward suites | `pixi.toml:662` `pyforge-steward-test`; `pixi.toml:669` `pyforge-steward-live-test` | `pixi run --frozen -e pyforge-steward pyforge-steward-test`; `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`, at `cc5673fc` | exit 0, 3085 and 33 passed; exit 0, 2609 and 75 passed |
| the full gate | `pixi.toml:1896` `pr-preflight` | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4`, at `cc5673fc`, clean tree | exit 0; 30 of 53 lanes ran, 23 skipped by their workflows' own path rules (`pyforge-steward-test` among the skipped, and run by hand above). The run on `681fd153` exited 1 on one test, noted under Review. A head after `cc5673fc` is gated again before it is pushed, and no row here can name the commit that holds it |

## Review

2026-12-23, first round, an independent reviewer on `b1fd974c..2fc8a9d5`: FAIL, two major and nine minor findings, each checked on the tree before it was acted on.

- Major, the outcome overclaimed: `cherry-pick`, `revert`, `rebase` and `am` can make a commit with no `commit-msg` hook run. The texts now say what the hook is certain for; a push-time check was weighed and left out (the epic's memlog).
- Major, a fixture address the hook passed: three platform tests hand git `fleet@test.local`. `.local` joins the reserved names, an address with no domain is refused, and a test holds a net over the addresses the tracked tests write.
- Minor, fixed: the key named for `author.email`, `committer.email`, an amended or picked commit and a worktree's own value; a test that stubbed what it claimed to test; a fixture docstring that was not true of one test; a crash on a name that is not UTF-8; a wrong time in this table (06:35:50 for 08:40:36) and a count that matched a second address; `.pre-commit-config.yaml` missing from `surface`.
- Minor, answered: no quoted words of the operator ask for a refusing hook. The Dream entry now says the operator asked for the cause and took up the task, and that the hook is the design.

2026-12-23, second round, a second independent reviewer on `b1fd974c..e933ae2e`: FAIL. Eight first-round findings closed; one text still overclaimed, and two rows waited on the gate.

- Blockers, both housekeeping the first fix had not reached: the script changed after its stamp, and the roadmap carried the capability's first wording. Stamped and regenerated.
- Major: the scan missed nine ways a test hands git an address, so "every address" was false. The scan now reads each line that names an identity key and the two under it, a test feeds it the forms, and the texts call it a net.
- Minor, fixed: the key named when a value carries marks git strips, when the role's own key holds another address, and when git guessed the address; a second test that ran `main` under the machine's identity; a comment that called `.local` addresses nobody's; the scan failing on a test deleted in the working tree; "every commit" said of months in which some commits carry the operator's identity.

2026-12-23, third round, a third independent reviewer on `681fd153`: FAIL on one false claim.

- Major: the second round's fix said `cherry-pick`, `revert`, `rebase` and `am` run the hook where they stop for a message. Measured on two gits, most such stops run no hook and `am` never does. The texts now state no rule about those commands: each can make a commit without the hook.
- Minor, fixed: a period at an address's end, which git keeps, and an empty role key, each of which made the refusal name no key; the requirement line said "where git read the address", which a hook cannot know when a key and the environment hold the same one, and now says "a configuration key that holds the address"; the scan read no `[user]` stanza and no raw `committer` line, stopped at an underscore, and was named as reading each way; its guard could be met by `tests/` alone; rows of this table with a wrong line or none.

The first full `pr-preflight` of this Story, on `681fd153`, exited 1 on one test: `scripts/.cap-citation-baseline.json` pointed at line 585 of the initiative ticket for a citation that the two new requirement lines had moved to 587. The pointer is corrected.

2026-12-23, fourth round, a fourth independent reviewer on `cc5673fc`: FAIL on one false claim, with the behaviour found right.

- Major: "names a configuration key that holds the address" was false where no key holds it and where `user.email` holds it but the role's own key wins. The requirement line, the docstrings and the capability's success text now say the hook says which configuration key gives the address, or that none does, and say which key that is.
- Minor, fixed: a value of marks alone (`<>`) read as unset; "at the next `git merge`" said of merges that make no commit; a comment that said the scan reached every place tests live; rows of this table with no file and line.

2026-12-23, fifth round, a fifth independent reviewer on `b46f4307`: FAIL on one narrow input.

- Major: with `user.email` set and empty, git writes an empty address from it and the hook said no configuration key gave it. Earlier rounds had found other inputs for which the hook named the wrong source. The hook no longer says which key gave an address, which no hook can know: it prints git's own listing of each key that sets an email, with its scope and file, and STEWRD-REQ-79 asks for that list.
- Minor, fixed: a docstring and a test docstring that were not true under a fixture identity or of a message refusal; a row that cited a pull request not yet opened; two files missing from `surface`; a test that could not tell a made-up file and scope from git's, now one that reads three keys of two files and two scopes.

2026-12-23, sixth round, a sixth independent reviewer on `91a35eea`: the change of design held, and no text says any more that the hook names the key that gave an address. FAIL all the same, on one narrow claim.

- Minor, and false: with `GIT_CONFIG` set, `git config` reads only the file it names and a commit does not, so the hook could say no key sets an email while the repository's did. The listing is read without that variable.
- Minor, fixed: an empty address refused, which a removed test had held and no new one did; `committer.email` in the listing and the no-key line absent beside a listing, which no test held; the `--reset-author` advice, which an amended fixture commit needs; a value split at a line tabulation.

2026-12-23, seventh round, a seventh independent reviewer on `1a8ae5b3`: PASS, with two minor findings, both fixed after it.

- A carriage return inside a name let a fixture's commit through: read as text, it broke git's line in two and the role was dropped. The hook decodes git's bytes itself, and a test commits under such a name.
- The hint's `--reset-author` advice had no test. One asserts it.

The verdict rule of the seventh round counted a claim that fails only under an input no tracked file and no ordinary use produces as a minor finding.

2026-12-23, a closing pass on the commit that marked this Story done (`d4aa3726`), by an eighth independent reviewer: the code sound, and FAIL on statements in the records. A team-memory record miscounted which rounds had failed on what, and said the rounds ended with a change that the sixth round had still failed on; this table gave 9 for a change that turns 1 test red, the change having been half made; the pull request's text counted four commits where there were five; and a second record named a test as the enforcer of a rule whose other half no test holds.

2026-12-23, a pass on the corrections (`737bc8eb`), by a ninth independent reviewer: FAIL. The recount was wrong again: by the reports only the fifth round failed on a wrong-source input. And a sentence here said the closing pass had found this section miscounting, which it had not.

2026-12-23, a pass on `d5068a64` after it merged, by a tenth independent reviewer: FAIL, on what the records said of the earlier passes. The record's sentence on how the two miscounts came about is removed, with the second rule it had gained; the sixth round's note now says which behaviour a removed test had held; the closing pass's note no longer counts its statements and names the one it had left out; and this section no longer says that it counts nothing.
