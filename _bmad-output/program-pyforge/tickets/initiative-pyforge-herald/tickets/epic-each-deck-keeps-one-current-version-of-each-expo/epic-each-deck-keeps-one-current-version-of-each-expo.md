---
type: epic
title: "Each deck keeps one current version of each export (spec-pyforge-herald CAP-53)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-53, HERALD-REQ-36, HERALD-REQ-37]
sources: []
companions: []
after: []
status: done
risk: low
---

# Each deck keeps one current version of each export (spec-pyforge-herald HERALD-CAP-53)

## Description

Minted 2026-09-28 from the station Dream's entry of the same date. It takes up the steward Dream's
2026-09-25 repo-size seed (`docs/dreams/pyforge-unifying-strategy.md`), which found `presentations/`
at 47% of the tracked tree and parked a "latest deck per topic" working set in the cutover's Story
44.5. The operator ruled on 2026-09-28 to spec it now, independent of the cutover: *keep the latest
deck per topic in `presentations/`; older dated versions are pruned or moved, and git history keeps
them.* Decisions D1–D5 are on the Spec memlog. Epic 28 is new, because Epic 27 belongs to HERALD-CAP-52.

**Measured 2026-09-28** (`c660efec81`):
- `presentations/` holds 944 tracked files and 134.69 MB.
- 118 dated export kinds; 62 carry more than one date.
- 74 superseded files (26 `.pptx`, 36 `.md`, 12 `.html`), 54.14 MB, across 11 topics.
- After the prune: 870 files and 80.55 MB, with the tracked tree at about 232 MB.

**The rule (D2):** a kind is one directory, the filename stem before `-YYYY-MM-DD`, and the
extension. The newest date is the current version, and a `.stamp.json` sidecar goes with its
file. This is the rule `docsite/build.py` `_listed_files`, `deck_pipeline._newest_dated_match`,
`deck_export.find_source` and `deck_facts._marp_source` already apply, so the prune changes no
published or pushed byte.

**HARD boundaries:**
- Superseded exports are deleted with `git rm`, never moved to an archive folder (D1).
- The rule has no exceptions (D4).
- No undated file under `presentations/` is touched: `project/*.dc.html`, the standalone posters,
  `facts.yaml`, `README.md`. The one exception is Story 28.1's correction of
  `pyforge-unifying-strategy/README.md`'s artifact tree (D5).
- No steward-owned text is edited: the Charter, steward's deferred-work ledger, and
  `.steward/deck-integrity-baseline.json`. That baseline is gitignored and exists on neither
  checkout. Steward Story 59.4's `deck-drift` fingerprints the one pulled Design artifact given as
  `--path`, so far only ever a `project/*.dc.html`, so there is nothing to re-stamp.
- Story 44.5's estate-move filter is not touched.
- The spec-surface reconcile is a memlog entry naming every removed path, followed by one scoped
  stamp per Spec the detector names, never a bare `--write-baseline`.
- Every PR carries the `maintenance` label.

## Outcome

Minted 2026-09-28 from the station Dream's entry of the same date.

## Requirements

- HERALD-CAP-53: each deck keeps one current version of each export
- CORE-CAP-8: the floor is enforced where the build happens.
- HERALD-REQ-36 (FR-9.1): Herald shall keep exactly one dated file, the newest, of each export kind under `presentations/` and delete the older versions ← HERALD-CAP-53
- HERALD-REQ-37 (FR-9.2): Each writer of a dated export shall retire the older versions of its kind after a successful write, never deleting another kind ← HERALD-CAP-53

## Done when

- Every story of this epic is done and requirements HERALD-CAP-53 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
