---
name: "a-station-s-refusal-or-finding-text-is-quoted-outside-its-pa"
description: "Before rewording a refusal text, grep every surface that quotes it and hold the quote against the constant"
metadata:
  type: feedback
---

A station's refusal or finding text is quoted outside its package: by a hand-written skill, by the compiled station skill, by a script constant and by a runbook. Tests on those surfaces pin the phrase as a literal, not against the constant, so a reword of the constant leaves every one of them green and stale.

**Why:** on 2026-12-23 marshal Story 141.3 reworded PARKED_REASON (core/status.py) and broke the phrase 'a released bmad-loop whose ticket mode marshal has verified against its harness range', which the run-watch skill, the compiled skill, scripts/bmad_v7_cutover.py and the cut-over runbook quote. Both pinning tests passed. An independent review found it.

**How to apply:** before the reword, grep the tree for a distinctive phrase of the old text. Add to the text and keep the quoted part word for word, or change every quoting surface in the same change. Add one test that asserts the quoted phrase is in the constant.

Enforcement: detector — src/shared/packages/pyforge-marshal/tests/unit/test_loop_homes_parked.py
