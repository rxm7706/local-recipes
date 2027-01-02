---
name: "a-pre-commit-hook-with-language-script-runs-as-system-python"
description: "A stdlib pre-commit hook reads origin/main through pyforge.core.gate_switch"
metadata:
  type: feedback
hub: "test-design"
---

A pre-commit hook with language script runs as system python3, which cannot import pyforge.core.gate_flags. Import pyforge.core.gate_switch instead, the stdlib origin/main and PR-base reader. Prove the skip with /usr/bin/python3 before the fix. Keep fail-open when the source is missing. Coverage-gate jobs on a bare estate Python use the same stdlib reader.

Enforcement: prose — A stdlib pre-commit hook reads origin/main through pyforge.core.gate_switch
