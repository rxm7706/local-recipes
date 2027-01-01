---
name: "while-pyforge-doctor-parallel-planning-is-on-a-bookkeeping-m"
description: "Bookkeeping appends to story-<slug>-bookkeeping.md while parallel_planning is on; readers merge those files"
metadata:
  type: feedback
---

WHILE pyforge.doctor.parallel_planning is on, a bookkeeping memlog (event) line (Surface reconcile or Story N.M landed) appends through scripts/memlog.py to story-<slug>-bookkeeping.md beside that Story. Pass --story with the Story slug. A reader of an initiative memlog merges every such file with .memlog.md. WHILE the flag is off, or the flag cannot be read, bookkeeping still appends to the shared memlog. Decision lines stay on the shared memlog. Doctor's package stays read-only, so the writer lives in scripts/memlog.py.

Why: doctor Story 95.1 (DOCTOR-CAP-123). Two branches that both appended bookkeeping to one initiative memlog conflicted on merge.

How to apply: append bookkeeping with the checkout memlog script: append --workspace <initiative> --story story-<slug> --type event --text "Surface reconcile ...". Treat an initiative memlog as the shared file plus every story-<slug>-bookkeeping.md under that initiative. Station code that reads a memlog uses the doctor merge helper; agents use the memlog script. Do not put the write in pyforge.doctor.

Enforcement: prose — the checkout memlog script write_bookkeeping and pyforge.doctor.memlog_bookkeeping.read_memlog
