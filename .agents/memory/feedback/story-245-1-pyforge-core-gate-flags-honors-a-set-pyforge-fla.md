---
name: "story-245-1-pyforge-core-gate-flags-honors-a-set-pyforge-fla"
description: "A fixture that sets PYFORGE_FLAGS_PATH keeps that tree's gate switch"
metadata:
  type: feedback
hub: "test-design"
---

Story 245.1: pyforge.core.gate_flags honors a set PYFORGE_FLAGS_PATH (or an explicit flags_path) and reads that fixture tree's switch, so origin/main does not override a fixture. The reader reaches the tree through ENV_FLAGS_PATH and resolve_flags_path, and does not spell PYFORGE_FLAGS_PATH as a second tree resolver.

Enforcement: prose — Story 245.1
