---
name: "verify-the-detector-not-just-the-artifact"
description: "A detector's output is a claim, not evidence; when it contradicts a hand-grounded doc, check the detector first"
metadata:
  type: feedback
---

Detectors are governance code, and governance code drifts. Their output needs the same verification as the artifacts they police.

**Why:** on 2026-07-25 two silent detector defects landed: `bmad_drift_check.phase_count()` regex-matched a helper as a phase and reported 23 where 22 run, and the number was copied into baselines and docs; `spec_surface_check` keyed surfaces by bare spec-dir name, so two same-named specs collided and one project's files went ungoverned. Both read green.

**How to apply:**
- When a detector contradicts a hand-grounded doc, check the detector before "fixing" the doc.
- Prefer registry- or manifest-derived counts to regex-over-source counts; when a regex is unavoidable, assert the match list, not its length.
- Before a `--write-baseline`, confirm each input of the fingerprint: a stamp freezes whatever the detector believed.
