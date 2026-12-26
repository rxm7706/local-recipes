---
name: "feed-reports-intent-run-reports-fact"
description: "Answer 'is it happening now' from the run's state, never a kept status: bmad-loop advances the status before review"
metadata:
  type: feedback
---

bmad-loop advances the status it keeps for a story from the dev session's own status, before that attempt is reviewed or accepted (`_post_dev_state_sync` in bmad-loop's `engine.py`: `review` when dev review is on, otherwise `done`), and its writer never regresses a status, so a review that then fails leaves it ahead of the facts. That status states intent; the run states fact.

**Why:** on 2026-07-31 this one asymmetry produced four defects: three stories (marshal 1.6, doctor 1.4, mason 1.3) read `done` while deferred and never merged, so the next run would have skipped them; a dashboard said "running nothing" about a story in review; an in-flight card keyed on worktree presence counted a deferred story whose worktree `keep_failed` had kept; and a story branch's diffstat read empty while 1,102 lines sat in a dangling commit. Read against bmad-loop 0.12.0 on 2026-12-02.

**How to apply:** for "is this happening now", read the run: `state.json` in the station's loop home (`tasks[key].phase`, `commit_sha`; `marshal homes` lists the homes) or a dispatch run's `journal.jsonl`. For "did it land", git decides (`git merge-base --is-ancestor`). `pixi run -e pyforge-guild story-status-check` flags a `done` row whose run says deferred, escalated or abandoned. Before calling a deferred attempt empty, follow `.agents/memory/feedback/pf-a-loop-story-deferred-with-no-commit-may-still-hold-its-work.md`.

Enforcement: prose — this record
