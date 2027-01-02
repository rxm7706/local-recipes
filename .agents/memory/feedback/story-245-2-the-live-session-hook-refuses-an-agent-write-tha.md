---
name: "story-245-2-the-live-session-hook-refuses-an-agent-write-tha"
description: "Prove a protected-mark meta-test on a scratch registry copy when the live write is hook-denied"
metadata:
  type: feedback
hub: "test-design"
---

Story 245.2: the live session hook refuses an agent write that clears a protected mark in scripts/gate_flags.toml. Prove test_each_named_protected_gate_is_marked can fail by mutating a scratch copy of the registry, never by editing the live file from the agent session.

Enforcement: prose — prove-a-test-can-fail-before-trusting-it
