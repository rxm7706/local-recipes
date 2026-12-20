---
name: "cogovernor-stamp-drifts-inflight-dispatch"
description: "Before stamping a Spec on main, check in-flight dispatch branches for files it governs; their landings will refuse"
metadata:
  type: feedback
---

A scoped spec-surface stamp on main re-records that Spec's file hashes and memlog state. A dispatch branch cut before the stamp, which changes files the same Spec governs, then reads those files as unreconciled once main is merged in, and its landing refuses at MRS-DISP-044, the merge-tree preview that re-runs the station's verify commands on the merged tree.

**Why:** on 2026-10-13 atlas Story 29.1's PR re-stamped `spec-pyforge-unifying-strategy`, a co-governor of an atlas test file, while steward Story 100.2 was in flight on its dispatch branch changing four files that Spec governs (the flag registry, its overlays and two flag tests). The landing refused at MRS-DISP-044 and the campaign marked the station blocked. The repair is on that Spec's memlog, `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-unifying-strategy/.memlog.md`, dated 2026-10-13.

**How to apply:** before stamping a Spec on main, list open dispatch branches (`git branch -r --list 'origin/dispatch/*'`) and compare `git diff --name-only origin/main...<branch>` with the Spec's surface. On an overlap, expect that landing to refuse: land the dispatch first, or plan its recovery. If it already refused, recover the branch as `.claude/memory/feedback/recover-a-refused-landing-branch.md` says (merge main, name the paths on the Spec's memlog, stamp scoped) and re-dispatch that one story.
