---
name: "story-243-2-derives-oracle-rows-from-steward-test-module-cit"
description: "Keep derived oracle citations in the module docstring so the 40-line window sees them"
metadata:
  type: feedback
---

Story 243.2 derives oracle rows from steward test-module citations plus the per-capability oracle-map yaml. _cited_caps reads the module docstring and the first 40 lines. A test the assembled map already assigns must cite its STEWRD-CAP in that window, and the split yaml row must list the same tests, or flag-ON derived, yaml and assembled disagree. Do not widen the scan to the whole file: later function docstrings can cite a CAP the assembled map assigns to another row.

Enforcement: prose — steward live oracle tests
