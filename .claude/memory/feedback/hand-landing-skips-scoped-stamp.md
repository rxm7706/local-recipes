---
name: "hand-landing-skips-scoped-stamp"
description: "Hand-merging a dispatch PR skips its spec-surface reconcile: do it by hand, or later landings refuse with MRS-DISP-048"
metadata:
  type: feedback
---

A dispatch landing reconciles spec-surface drift before it merges: it names the branch's own changed paths on each governing Spec's memlog and stamps those Specs scoped, the co-governor `spec-pyforge-core` (which governs every station's `src/`) included (`_reconcile_spec_surface_drift` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`, Story 53.2). A hand merge of the same PR skips that step, and its paths stay unnamed.

**Why:** the next station landing that touches station `src/` reads those unnamed paths as foreign drift and refuses with MRS-DISP-048, listing someone else's paths. On 2026-10-03 this blocked the scribe 26.1 and mason 27.1 landings on twelve paths left by hand-landed doctor, marshal and steward stories.

**How to apply:** before a hand-landing that changed governed paths, do AGENTS.md Pre-PR item 5 by hand for every governor, `spec-pyforge-core` included. To clear a backlog: `pixi run -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-core` refuses and prints the unnamed paths; attribute each with `git log -1 --first-parent origin/main -- <path>`; append one memlog event naming every path in full (`.claude/memory/feedback/a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md`); `git add`; then stamp scoped. Run it after any pending hand-landings merge so it covers them too.
