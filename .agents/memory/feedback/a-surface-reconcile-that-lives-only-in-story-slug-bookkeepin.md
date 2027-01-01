---
name: "a-surface-reconcile-that-lives-only-in-story-slug-bookkeepin"
description: "spec_surface_check _spec_lines reads the merged memlog, including per-Story bookkeeping"
metadata:
  type: feedback
---

A Surface reconcile that lives only in story-<slug>-bookkeeping.md still names its path for the stamp reader and for marshal landing refusals. scripts/spec_surface_check.py _spec_lines reads pyforge.doctor.memlog_bookkeeping.read_memlog, the same merge chain._contract_hash uses.

Enforcement: prose — scripts/spec_surface_check.py _spec_lines
