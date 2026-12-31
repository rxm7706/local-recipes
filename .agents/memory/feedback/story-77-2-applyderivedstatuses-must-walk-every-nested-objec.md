---
name: "story-77-2-applyderivedstatuses-must-walk-every-nested-objec"
description: "Dossier nested asserts rewrite by walking the whole document at Pages build"
metadata:
  type: feedback
---

Story 77.2: applyDerivedStatuses must walk every nested object, not only keys named asserts. All 26 dossier story/epic asserts live under sections. A test that greps the function name or rewrites YAML in Python still passes when nested asserts stay typed. Load through the loader rewrite, plant a stale nested assert, and fail the build when deck facts emit fails.

Enforcement: prose — herald live tests
