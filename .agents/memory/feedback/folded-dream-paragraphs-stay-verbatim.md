---
name: "folded-dream-paragraphs-stay-verbatim"
description: "Never edit a folded Dream section in place; amend it with a separate dated addendum paragraph after the block"
metadata:
  type: feedback
---

A section of a station Dream that holds a folded (archived) Dream is a verbatim mirror: doctor's fold-complete check reds when any paragraph longer than 80 characters of `archive/docs/dreams/<slug>.md` stops appearing, whitespace-collapsed, in the station Dream, docs/dreams/pyforge-<station>.md. Record a ruling that changes such a section as a separate paragraph after the list or table it amends (blank lines around it, e.g. `*Addendum <date> — …*`), plus the dated section the ruling belongs to.

**Why:** on 2026-10-31 (PR #2344) three in-place notes in the folded 2026-09-17 intelligence-hub section of the steward Dream turned CI red ("3 paragraphs missing ... of 80 long") although every other planning detector had passed locally. A list block is one paragraph, so adding a bullet inside it breaks the mirror too (`long_paragraphs` in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py`).

**How to apply:** a `touched` preflight (`PYFORGE_PREFLIGHT_SCOPE=touched`) runs only five fast-core detectors, and fold-complete is not one of them; the pre-push hook's default `full` scope runs it through `detectors-ci`. Before pushing a `docs/dreams/` edit, run `pixi run -e pyforge-guild fold-complete-check` and read its exit code (2 means a FAIL finding).
