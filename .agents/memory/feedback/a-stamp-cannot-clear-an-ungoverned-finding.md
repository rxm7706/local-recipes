---
name: "a-stamp-cannot-clear-an-ungoverned-finding"
description: "Clear an ungoverned spec-surface finding with a surface claim or a per-file allowlist line; a stamp never clears it"
metadata:
  type: feedback
---

Read a spec-surface finding's kind before choosing a remedy. `drift` (a governed file moved without its Spec's memlog moving) is baseline state: name the path on the memlog and stamp scoped. `ungoverned` (a tracked file that no Spec `surface:` claims and no line of `scripts/spec_surface_allowlist.txt` matches) is coverage, recomputed live on every run; `--write-baseline` cannot clear it.

**Why:** coverage is computed by `_governed_and_ungoverned` in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` from the surfaces and the allowlist, never from the baseline, so stamping an ungoverned finding is wasted work. The allowlist reports only a pattern that matches nothing, so a broad glob is invisible by construction: before the 2026-08-08 split of the blanket `scripts/**` line, it had absorbed 20 files, six of them detectors, with no finding. On 2026-09-14, 15 files under `docs/foundry/` read ungoverned until an allowlist line claimed them.

**How to apply:** for `ungoverned`, either claim the path in the owning initiative ticket's `surface:` mapping (a frontmatter change: a `Surface reconcile` memlog line, then a scoped stamp) or add one exact per-file allowlist line with its reason, never a glob. Files of a Dream with no Spec yet can only be allowlisted. The allowlist file is itself allowlisted, so editing it moves no Spec hash and needs no memlog or stamp.
