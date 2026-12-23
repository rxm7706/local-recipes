---
id: 1
type: story
title: "the commit-msg hook refuses a commit under a fixture identity"
parent: epic-a-commit-under-a-fixture-identity-is-refused
covers: [STEWRD-CAP-212, STEWRD-REQ-79]
after: []
refined: false
hitl: false
risk: low
---

# the commit-msg hook refuses a commit under a fixture identity

## Description

The commit-msg hook reads the author and the committer git will write, and refuses the commit when either email has no domain or sits in a reserved or single-label one. The refusal names the address and says which configuration key gives it, or that none does.

## Requirements

Verify: a test gives the hook a fixture identity and fails with the check reverted; a commit in a scratch repository under t@example.com is refused with exit 1 and names `user.email`, its file and scope, as the key that gives the address; an operator identity and an identity git cannot resolve pass; the scan of the lines where a tracked test names a git identity key finds no address the hook would pass; tests/scripts/test_commit_msg_hook.py and both steward suites exit 0; a full pr-preflight exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-a-commit-under-a-fixture-identity-is-refused/epic-a-commit-under-a-fixture-identity-is-refused.md
