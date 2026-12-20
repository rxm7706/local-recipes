---
name: "merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge"
description: "Merge story PRs with the marshal subject 'Merge <station>/<key> into main'; a UI default subject matches no shape"
metadata:
  type: feedback
---

Merge a story PR with the marshal subject (gh pr merge --merge --subject 'Merge <station>/<E-S> into main'), never the GitHub UI default, unless the branch is station-named. dispatch_land corroborates a landing from origin/main commit subjects; 'Merge pull request #N from <owner>/<free-form-branch>' matches no shape, so marshal does not corroborate the landing (`corroborated_merged_story_keys`, `dispatch_land.py:1772`) and the ticket's plan is not marked `done`, silently. Repair: re-run the landing so finalize marks the plan, or mark it with `tickets.py mark <ref> done` in a one-line follow-up PR merged with the marshal subject (mason 30.1: #2181 then #2182, 2026-10-13, an epics status line under v6).

Seen again: archive/.claude/memory/feedback/dispatch-landing-traps-learned-2026-10-07-nine-landings-in-o.md item (4) (2026-10-07, no PR): after a hand-landing also run `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> <worktree> --landing-subject ...` for the plan's `done` mark.
