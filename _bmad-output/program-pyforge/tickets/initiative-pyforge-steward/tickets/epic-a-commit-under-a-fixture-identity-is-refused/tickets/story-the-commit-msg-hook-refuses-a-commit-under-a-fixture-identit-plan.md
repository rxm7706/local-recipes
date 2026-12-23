---
title: "171.1: the commit-msg hook refuses a commit under a fixture identity"
type: bugfix
ticket: 1
created: '2026-12-23'
status: in-progress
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

Not built yet.
