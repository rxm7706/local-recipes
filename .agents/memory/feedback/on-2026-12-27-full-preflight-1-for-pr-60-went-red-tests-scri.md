---
name: "on-2026-12-27-full-preflight-1-for-pr-60-went-red-tests-scri"
description: "A tests/scripts test that imports yaml must importorskip it and be listed in tests/scripts/scripts-lib-test.txt"
metadata:
  type: feedback
---

On 2026-12-27 full preflight #1 for PR 60 went red: tests/scripts/test_spent_bmad_v7_scripts_have_left.py imported yaml, and a stdlib-only lane collects tests/scripts. The fix is pytest.importorskip('yaml') at module top plus a line in tests/scripts/scripts-lib-test.txt, which runs the file in pyforge-guild where PyYAML is installed; importorskip alone would leave the test unrun everywhere.

Enforcement: prose — the stdlib scripts lane reds on ModuleNotFoundError
