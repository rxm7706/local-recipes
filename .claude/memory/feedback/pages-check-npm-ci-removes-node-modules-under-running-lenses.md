---
name: "pages-check-npm-ci-removes-node-modules-under-running-lenses"
description: "Run pages-check and docs-site-validate-sidebar only after every node-driving agent is done; npm ci wipes node_modules"
metadata:
  type: feedback
---

In `pixi.toml`, `pages-check` depends on `pages-build`, which depends on `docs-site-install` (`npm ci` in `docs-site/`); `docs-site-validate-sidebar` and `docs-site-build` depend on the same install. `npm ci` deletes `docs-site/node_modules` before reinstalling it. `docs-site-validate-links` and `docs-site-validate-sidebar-order` have no install dependency.

**Why:** in the 2026-10-29 multi-lens review of PR #2274, six review lenses ran node probes against docs-site sources from one shared worktree, and the mutation lens's scratch copy symlinked that `node_modules`. An `npm ci` under them would have broken every probe mid-run and the symlink target.

**How to apply:** while several agents or lenses drive node in one tree, run only the two install-free validators. Queue `pages-check` (both flag states when the change is flagged) and `docs-site-validate-sidebar` after the last agent reports, serially in one background script, with TMPDIR off tmpfs (`.claude/memory/feedback/push-with-tmpdir-off-tmpfs.md`).
