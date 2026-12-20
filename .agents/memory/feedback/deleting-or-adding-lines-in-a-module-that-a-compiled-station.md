---
name: "deleting-or-adding-lines-in-a-module-that-a-compiled-station"
description: "When a change shifts lines a compiled station skill cites, re-anchor the skill in place at its version in that change"
metadata:
  type: feedback
---

Deleting or adding lines in a module that a compiled station skill cites by line (`[SRC:…:Lx]`, `[AST:…:Lx]` in `.agents/skills/pyforge-<station>/<version>/pyforge-<station>/SKILL.md`, and `source_line` in its `provenance-map.json`) moves every later citation, and the station's `test_skf_domain_skill.py` reds in `pyforge-<station>-live-test` ("models.py:557 does not name 'DoctorReport'"). Re-anchor the skill in place, at its current version, in the same change.

**Why:** doctor Story 21.17 (PR #2522, 2026-12-06) removed four lines from `models.py` and five from `sources/__main__.py`; the first review found two failures in doctor's live half. Doctor Story 78.3 had re-anchored the same way on 2026-12-02.

**How to apply:** Map each cited line from the pre-change file to the live file (difflib over unchanged lines), rewrite the citations in `SKILL.md` and the `source_line` values in `provenance-map.json`, set `source_commit` (and `commit_short`, grounding date and spec) in `provenance-map.json` and `metadata.json` to the commit that holds the source change, and add a dated "Re-anchored in place" note to `SKILL.md` and a Carry note to `skill-brief.yaml`. The version does not move, so no export, catalog or SKF block changes. Run `test_skf_domain_skill.py` before committing.
