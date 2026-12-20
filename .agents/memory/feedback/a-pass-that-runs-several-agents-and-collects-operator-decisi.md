---
name: "a-pass-that-runs-several-agents-and-collects-operator-decisi"
description: "A multi-agent pass persists its decisions in a tracked file before acting, and applies planning writes one at a time"
metadata:
  type: feedback
---

A pass that runs several agents and collects operator decisions writes those decisions into a tracked repo file before acting on them, and applies its planning writes one at a time.

**Why:** in the fleet readiness pass of 2026-09-09, decisions held only in a session's scratch folder were at risk of going with the session, and planning writers run in parallel collided on shared files.

**How to apply:** fan out to read, decide in one place, persist the decisions, then apply serially, one writer per station's ticket tree at a time.

Enforcement: prose — this record
