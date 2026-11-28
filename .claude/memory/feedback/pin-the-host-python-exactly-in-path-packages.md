---
name: "pin-the-host-python-exactly-in-path-packages"
description: "Pin python exactly in each path package's [package.host-dependencies]; pixi lock keeps stale pixi-build host records"
metadata:
  type: feedback
---

`pixi lock` re-solves a record only when the lock no longer satisfies its spec. The station packages' pixi-build host records (`- conda_source: <pkg>[hash] @ <path>` with host_packages) kept Python 3.14.7 to 3.15.2 under `python >=3.14` after every environment moved; only an exact host pin (`python = "3.14.10.*"` in each `[package.host-dependencies]`) moved them. Those records install and run their own Python whenever an environment builds the package. target-version-check now reports a build host off the declared version.

**Why:** PR #2417 (2026-11-27, steward Epic 149).

**How to apply:** Read the lock's build records, not only its environments, after moving Python.

**Source:** archive/.claude/memory/feedback/traps-met-holding-the-platform-to-one-pixi-one-python-and-on.md item (1), item (3)
