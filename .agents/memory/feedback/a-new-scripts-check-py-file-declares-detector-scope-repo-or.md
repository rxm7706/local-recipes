---
name: "a-new-scripts-check-py-file-declares-detector-scope-repo-or"
description: "A scripts/*_check.py file declares DETECTOR or detectors-ci reds a registry gap"
metadata:
  type: feedback
hub: "station-contracts"
---

A new scripts/*_check.py file declares DETECTOR = {"scope": "repo"} or DETECTOR = None. Without that declaration, scripts/detectors.py reports a registry gap and detectors-ci exits 1. Steward Story 211.10 met this on scripts/checkout_portability_check.py.

Enforcement: detector — tests/scripts/test_detectors_doctor_sources.py
