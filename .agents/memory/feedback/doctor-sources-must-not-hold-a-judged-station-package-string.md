---
name: "doctor-sources-must-not-hold-a-judged-station-package-string"
description: "Keep a judged station flag key out of doctor sources; read it from a doctor module outside sources/"
metadata:
  type: feedback
---

Doctor sources must not hold a judged station package string such as pyforge.steward. Story 243.2 preflight failed because sources/docs_currency.py named pyforge.steward.derived_registries in a read_boolean call. Read that flag from pyforge.doctor.derived_registries, the same pattern as derived_flag_checks.py, so docs-currency still honors the flag while the independence scan stays green. Do not weaken the independence test or allowlist docs_currency.py.

Enforcement: detector — src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py
