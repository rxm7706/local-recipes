---
type: epic
title: "A story spec says each frontmatter fact once"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-161]
sources: []
companions: []
after: []
status: done
risk: low
---

# A story spec says each frontmatter fact once

## Description

Minted 2026-10-11 from the station Dream's entry of the same date (duplicate frontmatter keys in story specs), on the
operator's ask "Do this task here: Stop story specs gaining duplicate frontmatter keys". The story fixes one defect of
shipped behaviour under the capabilities that shipped it, so no CAP is minted and no flag is added. It is a new epic
because the behaviour it fixes spans the verification of Epics 22 and 83 and the build-skill facts of Epics 74 and 87,
which are `done`. Doctor Story 42.1, the detector, is minted the same day and waits on this story through its own
`blocked` ledger row. **HARD boundaries:**
- Installed skill files under `.claude/skills/` are never edited; marshal's instruction to the build skills goes in
  `_bmad/custom/`.
- Marshal edits only the repeated frontmatter lines of a story spec and never round-trips a spec through a YAML
  serializer.
- Which occurrence is kept is git's fact (`VcsPort.line_blame_facts`, AD-33). When history cannot say, marshal
  refuses rather than guesses (AD-8).
- `_frontmatter_scalar`, the harness-done gate, `MRS-GATE-015` and the ruff and `environment.yaml` pre-verify steps
  do not change.

## Outcome

Minted 2026-10-11 from the station Dream's entry of the same date (duplicate frontmatter keys in story specs), on the operator's ask "Do this task here: Stop story specs gaining duplicate frontmatter keys".

## Requirements

- MARSHL-CAP-161: a session's self-report is input to verification, never the verdict

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-161 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 96` (ledger key `epic-96`: done).
