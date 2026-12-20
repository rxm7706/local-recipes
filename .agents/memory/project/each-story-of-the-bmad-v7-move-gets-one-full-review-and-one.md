---
name: "each-story-of-the-bmad-v7-move-gets-one-full-review-and-one"
description: "BMAD v7 move Stories: one full review, one re-review, Sonnet unless design-heavy; later findings are DW rows (bx)"
metadata:
  type: project
---

Each Story of the BMAD v7 move gets one full review and one re-review of its fixes, each in a session separate from the build. After the re-review, only a finding that shows a wrong verdict in real use sends the Story back; every other finding becomes a deferred-work row on the execution branch, written as the story spec's deferred: entries and ingested by scripts/deferred_work_intake.py. The reviewer runs on Sonnet unless the Story is design-heavy (operator ruling 2026-12-11 (bx), 'Review + one re-review (Recommended)'). Why: steward Story 164.8 took nine reviews, eight of them full reviews on Opus that each found new edge cases in a check whose design moved, and the operator ruled a budget to reach v7 faster. The rule is step 4 of 'Build one Story' on docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md, on refs/heads/bmad-v7-execution-2026-12-11.
