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

Minted 2026-12-23 from the station Dream's entry of that date, "A commit under a fixture identity is refused". A test fixture's identity sat in the clone's own git config from 2026-09-20 until 2026-12-23, and every commit made in the clone, its worktrees and its loop homes carried it. The path that wrote it closed the day it opened; nothing read a commit's author, so nobody saw what it had left.

## Outcome

A commit whose author or committer is a fixture's identity does not get made, and the refusal says where git read that identity.

## Requirements

- STEWRD-CAP-212: Steward's `commit-msg` hook shall refuse a commit whose author or committer email sits in a reserved or single-label domain.
- STEWRD-REQ-79 (FR-80): WHEN a commit's email sits in a reserved or single-label domain, the `commit-msg` hook shall exit 1 and name where git read it. ← STEWRD-CAP-212

## Done when

- Story 171.1 is done and STEWRD-CAP-212 holds: the hook refuses a commit under a fixture's identity, and its test fails with the check reverted.

## Boundaries

- Non-goal: rewriting published history; the fixtures, each of which writes into its own repository when no hook variable reaches it; a commit made with `git commit-tree`, which runs no hook.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-23, "A commit under a fixture identity is refused"
