---
title: "pyforge-doctor — Retrospective (Epic 87: Doctor runs the specification linter from its own package)"
project: pyforge-doctor
epic: 87
date: '2026-12-23'
created: '2026-12-23'
updated: '2026-12-23'
verdict: accepted-with-open-items
criteria: declared
headless: true
scope: 'Epic 87, Story 87.1, on branch bmad-7-3-move. The plan reads in-review. Written so the code→retro feeds edge stays current after doctor Story 87.1 moved Doctor package code on 2026-12-22.'
evidence:
  - 'commit 6b1a9241 doctor 87.1: the specification linter runs from Doctor''s package'
  - 'plan story-the-specification-linter-runs-from-doctor-s-package-plan.md Result: packaged linter, suites exit 0'
  - 'initiative memlog decision 2026-12-22 minting DOCTOR-CAP-114 / Epic 87'
---

# pyforge-doctor — Retrospective (Epic 87)

Story 87.1 moved BMAD-METHOD v7.2.1's `spec_lint.py` into Doctor's package because BMAD v7.3.0 ships none. The `spec-lint` gate now reads the packaged linter. Suites recorded on the plan exited 0.

Open: the plan still reads `in-review`. Independent review and landing are still owed. The linter does not yet read a v7.3.0 `-result.md`; marshal Story 141.1 owns where a build writes status.

No new detector is proposed from this retro. The chain-currency `code→retro` edge is the reason this file exists on 2026-12-23.
