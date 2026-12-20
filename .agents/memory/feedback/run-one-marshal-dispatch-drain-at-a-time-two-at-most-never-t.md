---
name: "run-one-marshal-dispatch-drain-at-a-time-two-at-most-never-t"
description: "Run at most two marshal dispatch drains at once; three exhausted the account's spend limit and killed every run"
metadata:
  type: feedback
---

Run one marshal dispatch drain at a time, two at most; never three stations at once.

**Why:** on 2026-09-21 three concurrent station drains exhausted the account's monthly spend limit within 8 to 33 minutes, and every running session died at once. Marshal's caps (max_parallel and the token caps in its policy) bound one run, not the account.

**How to apply:** queue the stations. When several sessions die together, read the tail of a session log for a spend or limit message before debugging the code.

Enforcement: prose — this record
