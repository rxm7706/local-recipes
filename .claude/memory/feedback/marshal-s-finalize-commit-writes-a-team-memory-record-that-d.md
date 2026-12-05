---
name: "marshal-s-finalize-commit-writes-a-team-memory-record-that-d"
description: "Drop the run-receipt memory record and memlog line a dispatch's finalize writes, before landing"
metadata:
  type: feedback
---

Marshal's finalize commit writes a team-memory record that describes the run, a hub line for it, and sometimes a memlog line on the station Spec. On steward 117.53, 117.49 and 117.50 these were receipts, not rules; on 117.50 they described a paused harness the interactive takeover replaced, and the memlog line failed scribe's test_spec_not_behind_memlog in pyforge-scribe-live-test. **How to apply:** in the fix-forward, revert the record, the hub line and any finalize memlog line to main's version unless one states a reusable rule; capture real rules separately with scribe capture.
