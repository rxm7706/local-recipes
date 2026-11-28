---
name: "write-durations-path-with-an-equals-sign"
description: "Write --durations-path=<path> with '='; a bare path value can move pytest's rootdir"
metadata:
  type: feedback
---

pytest reads a bare option value that names an existing path as a test path when it finds the rootdir: `--durations-path ../../tests/durations/platform.json` moved the rootdir to the repository root and dropped src/platform's addopts (15 AppRegistryNotReady errors). Write `--durations-path=<path>` in PYTEST_ADDOPTS. The space form still stands at other sites in the workflows (`grep -n -- '--durations-path ' .github/workflows/*.yml`); it is harmless only where the job already runs from the repository root, so pytest's rootdir cannot move, and the `=` form is the one to copy.

**Why:** PR #2409 (2026-11-26) and PR #2419 (2026-11-27).

**How to apply:** Grep workflows for `--durations-path ` with a space when adding a shard.

**Source:** archive/.claude/memory/feedback/traps-met-sharding-platform-ci-s-test-job-and-building-the-l.md item (2), archive/.claude/memory/feedback/traps-met-sharding-atlas-s-live-half-2026-11-27-pr-2419-stew.md item (2)
