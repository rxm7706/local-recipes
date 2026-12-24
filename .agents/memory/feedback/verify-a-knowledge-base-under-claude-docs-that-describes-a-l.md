---
name: "verify-a-knowledge-base-under-claude-docs-that-describes-a-l"
description: "Verify a library knowledge base against the versions pixi.lock holds for the environment that runs it"
metadata:
  type: feedback
---

Verify a knowledge base under `.claude/docs/` that describes a library against the versions `pixi.lock` holds for the environment that will run that library, and name that environment and those versions in the page's first section. Where no environment holds the library yet, solve from the floors and caps of the manifest that will consume it. A scratch environment solved with other bounds verifies a different stack: the manifests differ (the root `pixi.toml` and `src/shared/packages/pyforge-atlas/pixi.toml` set different bounds for `pandas`), and a floor alone ignores a cap.

**Why:** on 2026-12-24 pages on Kedro and Vizro were verified in a scratch environment solved with `pandas` below 3, while the environments that run those libraries held `pandas` 3. A run in a real environment showed the gap, and the pages had to mark their pandas-dependent statements as unverified.

**How to apply:** 1. Read the versions from `pixi.lock` for the named environment; parse the lock and trust no remembered bound. 2. State the environment and its versions at the top of the page, and each one that differs from what the page describes. 3. After merging `main`, search the page for "still", "is to be moved" and "today", and check each statement about this repository against the tree and `pixi.lock`; correct it as the page's own rule on revision allows.

Enforcement: prose — this record
