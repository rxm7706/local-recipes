---
name: "test-a-dataset-whose-save-writes-a-marker-a-staleness-reason"
description: "Test a dataset that writes a marker on save with a save then a load in one run, not with save alone"
metadata:
  type: feedback
---

Test a dataset whose save() writes a marker (a staleness reason, a status) with a save followed by a load in the same run, not with save alone: a load() that rewrites what save() wrote passes a save-only test and loses the marker for the next node.

**Why:** in atlas Story 36.1's live run (2026-10-19) a store's load() overwrote the token or switch reason its save() had written with a generic "no fetcher wired", and the next node in the same run read the wrong reason.

**How to apply:** assert on what load() returns after save(), in one test.

Enforcement: prose — this record
