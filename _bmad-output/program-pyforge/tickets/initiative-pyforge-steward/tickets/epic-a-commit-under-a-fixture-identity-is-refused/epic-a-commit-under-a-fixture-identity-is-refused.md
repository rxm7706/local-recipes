---
type: epic
title: "A commit under a fixture identity is refused (STEWRD-CAP-212)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-212, STEWRD-REQ-79]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
status: done
risk: low
refined: true
---

# A commit under a fixture identity is refused (STEWRD-CAP-212)

## Description

Minted 2026-12-23 from the station Dream's entry of that date, "A commit under a fixture identity is refused". A test fixture's identity sat in the clone's own git config from 2026-09-20 until 2026-12-23, and more than ten thousand commits carried it. The path that wrote it closed the day it opened; nothing read a commit's author, so nobody saw what it had left.

## Outcome

`git commit`, and a merge that makes a commit, refuse a commit whose author or committer is a fixture's identity, and the refusal lists each configuration key that sets an email, as git reports it. A fixture's identity in a clone's configuration is refused at the next `git commit` that runs its hooks, and may pass until then.

## Requirements

- STEWRD-CAP-212: Steward's `commit-msg` hook shall refuse a commit whose author or committer email has no domain or sits in a reserved or single-label one.
- STEWRD-REQ-79 (FR-80): WHEN the `commit-msg` hook refuses an email, the hook shall list each configuration key that sets an email, as git reports it. ← STEWRD-CAP-212

## Done when

- Story 171.1 is done and STEWRD-CAP-212 holds: the hook refuses a commit under a fixture's identity, its test fails with the check reverted, and the scan of the lines where a tracked test names a git identity key, a net and not a proof, finds no address the hook would pass.

## Boundaries

- Non-goal: rewriting published history; the fixtures, each of which writes into its own repository when no hook variable reaches it.
- Not always seen by the hook: git runs a `commit-msg` hook when `git commit` makes a commit and when `git merge` makes a merge commit, unless `--no-verify` is given. `cherry-pick`, `revert`, `rebase`, `am` and `commit-tree` can each make a commit without it, so a fixture's identity is refused at the next `git commit` that runs its hooks, and may pass until then. A clone with no hooks installed refuses nothing (installing them is STEWRD-CAP-154's). A check of the commits a push sends was weighed and left out (the epic's memlog, 2026-12-23).
- "Reserved" in STEWRD-CAP-212 means the names the hook's list holds, which the capability's block names. `internal`, `home.arpa`, `onion` and `alt` are not on it: measured on 2026-12-23, `t@foo.internal`, `t@x.home.arpa`, `t@abc.onion`, `t@x.alt` and `test@test.com` each pass.
- A worktree runs its own copy of the hook script. One whose copy predates Story 171.1 has no identity check until it is refreshed: on 2026-12-23 that was 14 of the clone's 16 worktrees, the eight loop homes among them (the epic's retrospective, item 1).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-23, "A commit under a fixture identity is refused"
