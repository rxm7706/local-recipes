---
name: "scripts-memlog-py-inserts-this-checkout-s-pyforge-core-and-p"
description: "The checkout memlog script puts checkout Doctor sources on sys.path so station Python still routes bookkeeping"
metadata:
  type: feedback
---

scripts/memlog.py inserts this checkout's pyforge-core and pyforge-doctor sources on sys.path before it imports Doctor, matching scripts/spec_surface_check.py. Steward estate reconcile and marshal landing launch scripts/memlog.py with that station's Python, which cannot import pyforge.doctor from the env. WHILE pyforge.doctor.parallel_planning is on, those launches still write per-Story bookkeeping. WHILE the flag is off, the shared memlog still receives the entry once.

Enforcement: prose — scripts/memlog.py _ensure_doctor_sources
