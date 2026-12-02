---
name: "stamp-a-foreign-spec-only-after-three-checks"
description: "Stamp another station's Spec to clear a gate only after proving no surface overlap, a first stamp and no pending drift"
metadata:
  type: feedback
---

`scripts/spec_surface_reconcile.py` is a repo-level verify gate with one exit code, so a finding owned by another station reds every story's landing, and "pre-existing, not ours" does not get past it. It exposes no stamp so that a producer cannot launder its own drift; that does not forbid reconciling another Spec's incomplete landing, provided the stamp launders nothing.

**Why:** on 2026-08-14, during steward Story 10.3, the gate failed on pyforge-mason's `spec-django-accelerator-framework` (now archived), which had landed a `surface:` with no memlog and no baseline entry: its contract hash was empty, so no governed change could ever reconcile (the `drift-blind` kind). A scoped first stamp of that one Spec cleared the gate. A scoped stamp refuses unnamed drifted paths only against an existing baseline entry; a Spec with none stamps as before (the `scripts/spec_surface_check.py` docstring, marshal Story 82.3), so the checks below stay manual.

**How to apply:** (1) diff the foreign Spec's `surface:` globs against your branch's changed paths; on any overlap, stop, or your drift hides under theirs. (2) Confirm the Spec has no key in `scripts/.spec-surface-baseline.json`: a first stamp sets a reference point, a re-stamp overwrites one. (3) `git diff <commit that landed the Spec> HEAD -- <its globs>` must be empty. Then stamp scoped, confirm the baseline diff adds exactly that one key, and record the reasoning on both Specs' memlogs.
