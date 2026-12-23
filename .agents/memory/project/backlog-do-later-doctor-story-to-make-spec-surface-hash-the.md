---
name: "backlog-do-later-doctor-story-to-make-spec-surface-hash-the"
description: "Backlog: spec-surface must hash checkout bytes so local and CI cannot disagree"
metadata:
  type: project
---

Backlog, do later: Doctor Story to make spec-surface hash the bytes a fresh checkout writes, or the git-cleaned blob (`git hash-object --path`), instead of raw worktree bytes.

Scope of that later Story:
- change `chain._sha1` and the stamp path that records `scripts/.spec-surface-baseline.json`
- add a test that plants `i/lf` + `w/crlf` on a governed text file and requires local spec-surface to match CI
- restamp every Spec baseline in the same change, because every stored hash moves
- widen the `.bat` stamp rule to any file whose worktree eol differs from checkout eol

Tracked as DW-doctor-2026-12-23-1 on `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`. Evidence: PR #10, `brain-methods.csv`, 2026-12-23.
