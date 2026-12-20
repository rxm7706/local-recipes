---
name: "consolidating-ci-lanes-diff-the-trigger-union"
description: "When merging CI workflows into one, compute the union of their path triggers per event by script and diff the new file"
metadata:
  type: feedback
---

Folding several workflows into one is a coverage change until proven otherwise. Compute the union of the originals' `paths:` filters per event with a script, diff the new workflow against it, and require that no path is lost for every event: `push` as well as `pull_request`.

**Why:** PR #1086 (2026-09-08) folded three workflows into `.github/workflows/pyforge-pip-install.yml`. The hand-written `pull_request` list kept all 13 paths, but `push` kept only 5, dropping `pixi.toml`, the pyforge skill and django portal globs and five more from the post-merge net. A narrowed trigger fails by not running, which looks like green; only a parity script caught it before the commit.

**How to apply:**
1. Read each original from git (`git show <rev>:.github/workflows/<f>`), parse it as YAML and union `paths:` per event.
2. Drop the workflows' own filenames before diffing, or every consolidation reports false losses.
3. Assert `union - new` is empty for each event and, where the originals agreed, that the `push` list equals the `pull_request` list.
4. To keep both events equal, share one list with a YAML anchor, as `.github/workflows/pages.yml` does (`paths: &pages_paths`, then `paths: *pages_paths`); it has run green on main since 2026-10-14. The "Actions does not support YAML anchors" comments in `platform-ci.yml` and `pyforge-pip-install.yml` are stale.
