---
name: "test-a-partial-clone-locally-before-proposing-one"
description: "Run detectors-ci in a local blob-less clone and count on-demand fetches before proposing a partial clone for CI"
metadata:
  type: feedback
---

A blob-less clone (`git clone --filter=blob:none --single-branch -u "git -c uploadpack.allowFilter=true upload-pack" file://<repo>`) cut main's history from 224 MB to 145 MB, but detectors-ci in it fetched about 8,000 blobs on demand and chain_currency_sweep_check timed out at 300 s. Count fetches with `git count-objects -v` (in-pack) before and after each suite; on CI each is a network round trip. The Detectors jobs keep full history. (Pages may use `--filter=blob:none`, never `tree:0`: steward's test_pages_workflow.py holds that.)

**Why:** PR #2431 (2026-11-27, steward Story 117.32).

**How to apply:** Prove any history-filter change with the jobs that read history, locally, before pushing it.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (1)
