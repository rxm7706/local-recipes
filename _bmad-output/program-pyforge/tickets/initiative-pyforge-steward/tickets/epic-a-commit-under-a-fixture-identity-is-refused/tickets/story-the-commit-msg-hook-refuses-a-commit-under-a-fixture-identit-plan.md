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
surface: ["scripts/commit_msg_hook.py", "tests/scripts/test_commit_msg_hook.py", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 171.1 plan

## Intent

A test fixture's identity, `t` and `t@example.com`, sat in the clone's own `.git/config` from 2026-09-20 to
2026-12-23 and authored every commit made in the clone, its worktrees and its loop homes. The path that wrote
it closed the day it opened, and the stanza is gone. This Story adds the check that was missing: a commit
under a fixture's identity is refused when it is made, and the refusal says where git read the identity.

## Tasks

1. Write the hook's tests first and run them red: an address in a reserved or single-label domain is a
   fixture's and any other is not; `main()` refuses on the author, on the committer alone, and beside a
   message refusal; an identity git cannot resolve passes; and git itself refuses a commit in a scratch
   repository whose hook is the script, under the pair in its config and under `--author`.
2. Add the check to `scripts/commit_msg_hook.py`, stdlib only: read the author and the committer with
   `git var`, judge each email, and name the configuration file and scope `user.email` came from, or the
   environment and the command line when it did not.
3. Show the tests fail with the check reverted.
4. Refuse a commit in this worktree through the installed hook, and make one under the operator's identity.
5. Add the oracle-map row, the ledger and id-map rows, regenerate the TEA matrix and the roadmap, and stamp
   the governing Spec scoped.

## Verification

- `pixi run -e pyforge-ci pyforge-doctor-scripts-test`
- `pixi run -e pyforge-steward pyforge-steward-test`
- `pixi run -e pyforge-steward pyforge-steward-live-test`
- `pixi run -e pyforge-guild lint-types`
- `pixi run -e pyforge-guild detectors-ci`
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`

## Result

Status: built, in review.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-212 — the rule | `scripts/commit_msg_hook.py:53` the reserved names; `:144` `is_fixture_email`: a reserved domain, a name under one, or a domain of one label | `pytest tests/scripts/test_commit_msg_hook.py` (`:187`, eleven addresses; `:201`, five that are not) | 39 passed |
| STEWRD-CAP-212 — the refusal | `scripts/commit_msg_hook.py:162` `_commit_identities` reads the author and the committer with `git var`; `:206` `main` judges them; `:215` exit 1 on either refusal | `tests/scripts/test_commit_msg_hook.py:205`, `:221`, `:240`; `:231` an identity git cannot resolve passes | passed |
| STEWRD-REQ-79 — where git read it | `scripts/commit_msg_hook.py:174` `_where_git_read`: the file and scope of `user.email` when it is the address, else the environment or the command line | `tests/scripts/test_commit_msg_hook.py:284` git refuses a commit in a scratch repository under the pair and names `.git/config (local scope)`; `:302` under `--author` | passed |
| red first | the check reverted in `main` (`fixtures = []`) | `pytest tests/scripts/test_commit_msg_hook.py` | 5 failed, 34 passed; 39 passed with the check back |
| the installed hook | `.pre-commit-config.yaml:21`, hook `commit-msg-no-attribution` | in this worktree: `git commit --allow-empty -m "Probe the identity refusal" --author "t <t@example.com>"` | exit 1, "author: t@example.com, read from the environment or the command line", `HEAD` unchanged; the commit `5bd314fc` under the operator's identity passed the same hook |
| the cause, measured | `scripts/pre_push_preflight.sh:145` unsets git's locator variables | a scratch repository with a pre-push hook, a linked worktree and a fixture of its own | pushed from the linked worktree, the hook's environment held `GIT_DIR=<clone>/.git/worktrees/linked` and the fixture's `git -C <fixture> config user.email` landed in the clone's `.git/config`; pushed from the plain checkout, it landed in the fixture |
| the cause, dated | the history before the 2026-12-20 reset | `git log --all --author=t@example.com` on the reset's mirror | the first commit the pair authored, 2026-09-20 09:13:02, is the commit that added `scripts/pre_push_preflight.sh`; the last local commit before it, 06:35:50, carries the operator's identity |
| the clone today | the clone's `.git/config` holds no `[user]` stanza | `git config --show-origin --show-scope --get-all user.name`, after a full `pr-preflight` and after a push through the hook | one line, global scope |
| oracle map, ledger, id map | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:223`; `docs/foundry/capability-ledger.yaml:6632`; `docs/foundry/capability-id-map.yaml:2110` | `pytest` on steward's `meta/test_oracle_map.py`, `meta/test_cap_citations.py`, `meta/test_station_tests_trigger_map.py`, `meta/test_public_contract.py` | 138 passed |
| detectors, lint and types | staged tree | `pixi run -e pyforge-guild detectors-ci`; `pixi run -e pyforge-guild lint-types` | exit 0; exit 0 |
