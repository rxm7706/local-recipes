---
name: "after-a-change-stamps-spec-pyforge-doctor-s-spec-surface-bas"
description: "A docs regeneration never rewrites docs/map.yaml, so it cannot red spec-surface after a doctor stamp; stamp once, last"
metadata:
  type: feedback
---

A docs regeneration (`docs-roadmap` and the other generators) writes only its page, never `docs/map.yaml`, and a run whose body would not change writes nothing (doctor Story 30.6, 2026-12-17). So a `spec-pyforge-doctor` stamp is no longer undone by a later regeneration; only an edit of a file in the Spec's surface, `docs/map.yaml` included when a page is added or its row changed by hand, moves it again.

**Why:** the BMAD v7 planning change (PR #2528, 2026-12-06/07) re-verified a docs page, stamped doctor, then regenerated the roadmap after the next fix; `detectors-ci` failed on `docs/map.yaml` twice, because each run then rewrote the map's generated stamps. Story 30.6 removed those stamps.

**How to apply:** land the regenerated page with the change that moved it. When doctor's surface moved, append one `Surface reconcile <date>: <full paths> …` line on `spec-pyforge-doctor` naming every moved path, `git add`, and stamp scoped once, after the change's last edit: `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec pyforge-doctor/spec-pyforge-doctor`.
