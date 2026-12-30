---
name: "story-96-1-metadata-cleanup-by-permanent-and-story-cleanup-p"
description: "Permanent flag class gate behavior tied to pyforge.doctor.permanent_flags"
metadata:
  type: feedback
---

Story 96.1: metadata cleanup_by permanent and story cleanup prefix permanent; when pyforge.doctor.permanent_flags renders ON in every environment, flag_gate_check skips flag-clock-overdue and flag-default-env-mismatch for permanent flags; OFF keeps legacy 90-day clock for all flags including permanent-marked tree entries.

Enforcement: detector — flag-gate-check
