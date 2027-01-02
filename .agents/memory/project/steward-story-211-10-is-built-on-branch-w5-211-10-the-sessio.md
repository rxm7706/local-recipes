---
name: "steward-story-211-10-is-built-on-branch-w5-211-10-the-sessio"
description: "Story 211.10 flag registration is an operator patch; push waits on that key"
metadata:
  type: project
hub: "project"
---

Steward Story 211.10 is built on branch w5-211-10. The session hook refused agent writes to scripts/gate_flags.toml, src/platform/config/flags.json and src/platform/config/flag-overlays.json. Flag-gate reds a built Story whose key is absent from flags.json, so the pre-push preflight refuses the push until the operator applies the flag registration. Do not skip the pre-push hook to land that red.
