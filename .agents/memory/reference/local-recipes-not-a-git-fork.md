---
name: "local-recipes-not-a-git-fork"
description: "local-recipes shares no git history with conda-forge/staged-recipes and has no upstream remote; it is not a fork"
metadata:
  type: reference
---

`rxm7706/local-recipes` is an independent repository, not a fork of `conda-forge/staged-recipes`: it inherited staged-recipes' linter and CI conventions, never its commits. Its only root commit is a "first commit" of 2025-04-13 that staged-recipes does not contain, and the GitHub API reports the repository as `fork: false` (both re-verified 2026-12-02). There is nothing to sync from staged-recipes.

**Why:** an `upstream` remote pointing at staged-recipes, added 2026-04-19, was fetched about 160 times by editors' `git.autofetch` (reflog signature `fetch upstream --recurse-submodules=no --progress --prune`). Each fetch dropped conda-forge commits into date-sorted graph views, so the repository looked as if it tracked upstream. The remote was removed on 2026-07-30 after `git merge-base` found no common ancestor.

**How to apply:** do not add staged-recipes, or any foreign URL, as a remote here; the session hook denies it (`outward-git-push` in `docs/governance/guild-roster.json`) and hands the command to the operator. A commit graph that shows conda-forge history means a stray remote, not a merge. `gh pr create` still names `--repo rxm7706/local-recipes`, per AGENTS.md § Policy.
