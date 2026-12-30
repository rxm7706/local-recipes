---
name: "story-96-3-removed-shipped-clocks-and-shipped-booleans-the-f"
description: "Keep shipped flag keys as text in core and platform flag tests for flag-gate"
metadata:
  type: feedback
---

Story 96.3 removed _SHIPPED_CLOCKS and _SHIPPED_BOOLEANS. The flag gate still reads test_flags.py and test_openfeature_file_flags.py as text for landed stories whose Verification names those files, so each current tree key stays listed there as _FLAG_GATE_KEYS. A new flag's own two-state test names its key; the shipped-tree checks themselves derive from the registry.

Enforcement: detector — flag_gate_check
