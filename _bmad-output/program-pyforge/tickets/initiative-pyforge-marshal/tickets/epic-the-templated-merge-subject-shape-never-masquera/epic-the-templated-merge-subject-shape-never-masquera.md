---
type: epic
title: "The templated merge-subject shape never masquerades as a same-numbered story from another project"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The templated merge-subject shape never masquerades as a same-numbered story from another project

## Description

**Goal:** close the sibling gap `docs/dreams/marshal-land-cross-project-story-key-collision.md`'s
own 2026-09-09 fix deliberately left open — `pyforge.core.landing_evidence.
parse_templated_merge_subject` (the AD-24 `"Merge {key} into main"` shape, tried first in
`classify_merge_subject`'s precedence chain) is the one parser among five with no `project_slug`
scoping, since the templated subject carries no station token in its own text. Confirmed live
2026-09-11: `merged_story_keys(subjects, 'Merge {key} into main', 'pyforge-doctor')` against real
`main` returned 129 keys, a majority attributable to other stations. Caused 3 false "already
merged" dispatch verdicts and 1 orphaned dev session during doctor's Epic 22 dispatch the same
day, all recovered by hand.

**HARD boundary:** the fix scopes ONLY the templated shape's corroboration; the already-shipped
GitHub PR-merge fix (`_branch_belongs_to_project`) is untouched.

## Outcome

Goal: close the sibling gap `docs/dreams/marshal-land-cross-project-story-key-collision.md`'s own 2026-09-09 fix deliberately left open — `pyforge.core.landing_evidence.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 35` (ledger key `epic-35`: done).
