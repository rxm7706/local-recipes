---
name: "story-72-3-added-the-gate-switch-sentences-to-agents-md-pre"
description: "When AGENTS.md is within a few dozen bytes of the D6 cap, shorten restatements outside bmad:context"
metadata:
  type: feedback
---

Story 72.3 added the gate-switch sentences to AGENTS.md Pre-PR item 2, outside the bmad:context markers. The root sat 22 bytes under ruling D6's 16384-byte cap, so two restatements outside that block were shortened until the file fit. Do not hand-edit the managed block to make room.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
