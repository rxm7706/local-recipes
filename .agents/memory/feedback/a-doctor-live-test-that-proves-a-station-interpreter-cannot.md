---
name: "a-doctor-live-test-that-proves-a-station-interpreter-cannot"
description: "Doctor-live launches the memlog script with this env Python and site packages skipped"
metadata:
  type: feedback
---

A doctor-live test that proves a station interpreter cannot import Doctor from the env launches the checkout memlog script with this suite interpreter and site packages skipped. Do not require a sibling pixi env interpreter that CI doctor-live-test does not install.

Why: PR 106 doctor-live-test (1) failed because the test asserted .pixi/envs/pyforge-steward/bin/python and pyforge-marshal existed. Local machines that had installed those envs stayed green.

How to apply: run the suite interpreter with site packages skipped and PYTHONPATH cleared, assert that interpreter cannot import Doctor, then launch the checkout memlog script the same way and require two bookkeeping branches to merge.

Enforcement: detector — src/shared/packages/pyforge-doctor/tests/unit/test_live_memlog_bookkeeping.py
