---
name: "never-inspect-state-with-a-discarding-git-command"
description: "Inspect git state with git status or git branch --show-current, never with checkout <ref> -- . or reset --hard"
metadata:
  type: feedback
---

`git checkout <ref> -- .`, `git checkout .`, `git restore .` and `git reset --hard` overwrite every tracked path with no prompt and no dry run, so running one for a read-only purpose (to check the branch, or whether something changed) silently discards every uncommitted edit. A command whose semantics include discarding is never read-only, whatever it is run for.

**Why:** 2026-09-12, the CAP-3 CRC exercise: `git checkout main -- .`, run only to check the branch before committing, reverted three fresh uncommitted edits (a chart env-wiring fix, a values comment, a new regression test) without a word; they were redone from memory. No session hook refuses these forms: `docs/governance/guild-roster.json` `session_denials` names none of them.

**How to apply:** Read state with `git status`, `git branch --show-current`, `git diff` and `git log -1`. Before any command that can discard (`checkout` or `restore` with a path, `reset --hard`, `clean`), run `git status --porcelain` and commit first, or stash with a tagged `git stash push -u -m <tag>`.
