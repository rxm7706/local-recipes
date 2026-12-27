---
name: "the-gate-runs-record-loss-check-without-strict-so-a-reworded"
description: "Run record-loss-check --strict on a rename or bulk-rewrite branch"
metadata:
  type: feedback
---

The gate runs record-loss-check without --strict, so a reworded or removed record line passes it: it names a record file that is gone, emptied, replaced or moved, or a lost memlog entry, deferral row or Dream section, never a reworded line. On 2026-12-26 a rename reworded 16 lines in three dated records and the full preflight passed. Run python scripts/record_loss_check.py --strict before a rename or bulk-rewrite pull request.

Enforcement: prose — Run record-loss-check --strict on a rename or bulk-rewrite branch
