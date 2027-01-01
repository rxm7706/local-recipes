---
name: "while-pyforge-doctor-narrowed-docs-checks-is-on-scripts-spec"
description: "WHILE narrowed_docs_checks is on the stamp writes nothing; detectors-ci still runs the read-only verdict"
metadata:
  type: feedback
---

WHILE pyforge.doctor.narrowed_docs_checks is on, scripts/spec_surface_check.py --write-baseline writes nothing and a landing writes no stamp. detectors-ci still runs the read-only spec-surface verdict (python -m pyforge.doctor.sources spec-surface). WHILE the flag is off, or the flag cannot be read, the stamp still runs.

Enforcement: detector — spec-surface-check
