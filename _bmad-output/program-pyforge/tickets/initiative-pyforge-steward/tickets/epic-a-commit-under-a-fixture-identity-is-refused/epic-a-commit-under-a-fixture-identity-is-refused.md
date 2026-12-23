---
type: epic
title: "A commit under a fixture identity is refused (STEWRD-CAP-212)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-212, STEWRD-REQ-79]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: low
refined: true
---

# A commit under a fixture identity is refused (STEWRD-CAP-212)

## Description

Minted 2026-12-23 from the station Dream's entry of that date, "A commit under a fixture identity is refused". A test fixture's identity sat in the clone's own git config from 2026-09-20 until 2026-12-23, and more than ten thousand commits made in the clone, its worktrees and its loop homes carried it. The path that wrote it closed the day it opened; nothing read a commit's author, so nobody saw what it had left.

## Outcome

`git commit` and `git merge` refuse a commit whose author or committer is a fixture's identity, and the refusal says where git read that identity. A wrong identity in a clone's configuration is reported at the first ordinary commit.

## Requirements

- STEWRD-CAP-212: Steward's `commit-msg` hook shall refuse a commit whose author or committer email has no domain or sits in a reserved or single-label one.
- STEWRD-REQ-79 (FR-80): WHEN the `commit-msg` hook refuses a commit for its email, the hook shall exit 1 and name where git read the address. ← STEWRD-CAP-212

## Done when

- Story 171.1 is done and STEWRD-CAP-212 holds: the hook refuses a commit under a fixture's identity, its test fails with the check reverted, and the scan of the lines where a tracked test names a git identity key finds no address the hook would pass.

## Boundaries

- Non-goal: rewriting published history; the fixtures, each of which writes into its own repository when no hook variable reaches it.
- Not always seen by the hook: git runs `commit-msg` for `git commit` and `git merge`. `cherry-pick`, `revert`, `rebase` and `am` run it only where they stop for a message, and `commit-tree` never does, so the identity they write is refused at the next ordinary commit and not always at those. A check of the commits a push sends was weighed and left out (the epic's memlog, 2026-12-23).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-23, "A commit under a fixture identity is refused"
