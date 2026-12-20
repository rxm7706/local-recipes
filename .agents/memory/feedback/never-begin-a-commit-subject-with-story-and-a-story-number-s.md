---
name: "never-begin-a-commit-subject-with-story-and-a-story-number-s"
description: "Never begin a commit subject with 'Story N.M'; on a station's branch it reads as that Story's landing"
metadata:
  type: feedback
---

Never begin a commit subject with "Story" and a story number (Story N.M), unless the commit really is that Story's own landing.

**Why:** pyforge-core's landing evidence (`src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py`, `_STORY_DIRECT_COMMIT_SUBJECT_RE`) reads such a subject as a direct landing of that Story when the commit's branch belongs to the station; a planning commit about Story 44.1 once made dispatch report that key completed, with no changes, for good. Story 50.4 narrowed the match to the station's own branches; it did not remove it.

**How to apply:** phrase the subject another way ("Add Story 44.1's plan", "Start scribe's Story 46.1"). The commit-msg hook (`scripts/commit_msg_hook.py`) only warns on subject shape and does not refuse this one.

Enforcement: prose — this record
