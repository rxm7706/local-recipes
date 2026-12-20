---
name: "a-trailing-slash-gitignore-rule-skips-a-symlink"
description: "Ignore a path that may be a symlink with a .gitignore rule without a trailing slash; dir/ matches directories only"
metadata:
  type: feedback
---

A `.gitignore` pattern that ends in `/` matches only real directories. Where the same path is a symlink, git reports it as an untracked file. Ignore such a path with a pattern that has no trailing slash, which matches both.

**Why:** on 2026-07-25/26 the rule `_bmad-output/projects/*/implementation-artifacts/` covered the directory in a normal checkout, but in a bmad-loop home that path is a symlink back to the primary checkout's Tier-3 store. It showed as untracked, and `bmad-loop run` refused to start on a dirty worktree. The repository `.gitignore` now carries both forms, with the reason, near its top.

**How to apply:** for any path a tool may replace with a symlink (Tier-3 backlinks, cache links), write the ignore pattern without the slash, and confirm it with `git check-ignore -v <path>` in a checkout where the path is a link.
