---
name: "prove-a-probe-commit-landed-before-reset-hard"
description: "Before git reset --hard HEAD~1 drops a probe commit, prove the probe is HEAD; a hook-refused commit never landed"
metadata:
  type: feedback
---

A commit that a `commit-msg` or `pre-commit` hook refuses never lands, so `HEAD` is still the previous real commit. A following `git reset --hard HEAD~1`, meant to drop the probe, removes a real commit instead and wipes every uncommitted tracked change, printing nothing about the working tree.

**Why:** 2026-09-20, landing steward Story 66.2 (the pre-commit set): a probe commit the `commit-msg` hook refused was "dropped" this way, which moved the branch back one real commit and discarded about 1,000 files of uncommitted tracked changes (the Story 66.1 reformat, pyproject and pixi edits, the mints). Untracked files survived; the rest took about an hour to re-derive.

**How to apply:** Commit real work before probing a hook. Probe with `git commit --allow-empty -m <known-good or known-bad message>` and read `git log --oneline -1` after each attempt; never assume the commit happened. To drop a probe, first check that `git log --oneline -1` names it, then prefer `git reset --soft HEAD~1`.
