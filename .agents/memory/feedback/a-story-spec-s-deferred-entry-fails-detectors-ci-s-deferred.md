---
name: "a-story-spec-s-deferred-entry-fails-detectors-ci-s-deferred"
description: "Ingest a story spec's deferred entry with deferred_work_intake --fix; editing its summary orphans the twin"
metadata:
  type: feedback
---

A story spec's deferred: entry fails detectors-ci's deferred-work check (spec-frontmatter-only-deferral) until python scripts/deferred_work_intake.py --fix --project <station> ingests its twin into the station's deferred-work ledger; --project takes the short name (herald), not pyforge-herald. The twin's fingerprint covers the summary, so editing the entry's summary later orphans the twin: on an unmerged branch, reset the ledger to main and ingest again. The new row stales docs pages that list the ledger under sources: (move their verified: date) and the roadmap's open-deferred counts (commit, regenerate on the clean body, commit again), each with a doctor memlog line and a scoped stamp.

**Why:** 2026-12-05, herald 72.1 and steward 117.52 each needed extra full preflights to clear this chain one detector at a time.

**How to apply:** when a story spec records a deferral, run the intake, docs-roadmap and detectors-ci before the full preflight.
