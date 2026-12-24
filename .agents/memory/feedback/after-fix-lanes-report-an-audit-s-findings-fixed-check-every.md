---
name: "after-fix-lanes-report-an-audit-s-findings-fixed-check-every"
description: "After fix lanes, independent checkers search the whole surface for each wrong form, not the named lines"
metadata:
  type: feedback
---

After fix lanes report an audit's findings fixed, check every finding against the merged tree with agents that did not write the fixes, and brief them to search the whole surface for the wrong form, not only the lines the finding named. On 2026-12-23 fix lanes reported 139 conda-forge-expert findings fixed; five checkers, one for each lane of findings, found 111 fixed and 28 corrected in the named place and still wrong in another file (the same sentence sat in SKILL.md, a guide, a reference page, the cheatsheet or a pixi task text). Ask each checker for one line a finding in a fixed shape, and for a block naming every file:line still wrong with the sentence it should become, so the lead can correct the leftovers from the block alone.

Enforcement: prose — the lead's fold procedure
