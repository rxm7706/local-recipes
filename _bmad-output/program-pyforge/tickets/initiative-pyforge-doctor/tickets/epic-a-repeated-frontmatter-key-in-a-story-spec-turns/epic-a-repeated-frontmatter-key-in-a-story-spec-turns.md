---
type: epic
title: "A repeated frontmatter key in a story spec turns Detectors red (spec-pyforge-doctor CAP-81, CAP-86)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-81, DOCTOR-CAP-86]
sources: []
companions: []
after: []
status: done
risk: low
---

# A repeated frontmatter key in a story spec turns Detectors red (spec-pyforge-doctor DOCTOR-CAP-81, DOCTOR-CAP-86)

## Description

Minted 2026-10-11 from the station Dream's entry of the same date (duplicate frontmatter keys in story specs), on the
operator's ask "Do this task here: Stop story specs gaining duplicate frontmatter keys". 37 tracked story specs repeat
`followup_review_recommended` or `review_loop_iteration`, and readers disagree on them: PyYAML, and so Doctor's own
reader, keeps the last occurrence, while marshal's keeps the first. Marshal Story 96.1 stops the writer and cleans the
37. This epic adds the detector that keeps a repeat off `main`. The story is a new source under DOCTOR-CAP-81, with DOCTOR-CAP-86,
so no CAP is minted. It opens its own epic rather than reopening Epic 28, because it waits on another station.
**HARD boundaries:**
- `_frontmatter_parse_text`, `_frontmatter_parse` and every existing source's verdict do not change.
- The source reads tracked story specs only and never edits one.
- A block it cannot read is reported, never passed.
- The story's ledger key is minted `blocked` on marshal 96.1, a cross-station gate the operator flips.

## Outcome

Minted 2026-10-11 from the station Dream's entry of the same date (duplicate frontmatter keys in story specs), on the operator's ask "Do this task here: Stop story specs gaining duplicate frontmatter keys".

## Requirements

- DOCTOR-CAP-81: a frontmatter reader that stops at the fence, not at the first dashes
- DOCTOR-CAP-86: a done story's recommended follow-up review is carried, and Doctor checks it on every PR

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-81, DOCTOR-CAP-86 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 42` (ledger key `epic-42`: done).
