---
name: "name-shard-artifacts-per-group"
description: "Upload one coverage artifact per shard named <half>-<group> and check the gate's glob reads them all"
metadata:
  type: feedback
---

A matrix job uploads one artifact per shard: rename the report to `<half>-<group>.json`, name the artifact `<half>-<group>`, and check the gate job already globs every shard (`coverage-atlas-*`, `atlas-live*.json`). The gate's pixi task must read the same glob as the CI gate job, or the preflight selection tests fail with "Extra items".

**Why:** PR #2419 and PR #2446 (2026-11-27).

**How to apply:** Diff the gate's glob against the artifact names after sharding.

**Source:** archive/.claude/memory/feedback/traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md item (5)
