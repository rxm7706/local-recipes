---
name: "doctor-ticket-tree-shapes-must-register-story-slug-result-md"
description: "Ticket-tree story result classify before story leaf"
metadata:
  type: feedback
---

Doctor TICKET_TREE_SHAPES must register story-<slug>-result.md as tracked:run-result before the story leaf regex; first match wins (Story 93.1 / DOCTOR-CAP-121).

Enforcement: detector — src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py, src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py
