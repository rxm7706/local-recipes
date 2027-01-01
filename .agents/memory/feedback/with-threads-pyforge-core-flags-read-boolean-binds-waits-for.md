---
name: "with-threads-pyforge-core-flags-read-boolean-binds-waits-for"
description: "read_boolean evaluates the flagd provider one thread at a time; a caller must not lock only its own flag read"
metadata:
  type: feedback
hub: "feedback"
---

With threads, pyforge.core.flags.read_boolean binds, waits for and evaluates the flagd provider under one process-local lock, so a second thread reads the tree's value and not the default. Do not move that lock into one caller. Another thread can read another flag through the same provider, and each read would still race.

Enforcement: detector — src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py
