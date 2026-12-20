---
name: "add-story-to-existing-epic-no-skill-fits"
description: "Never run bmad-create-epics-and-stories on a populated epics.md; its step 1 copies the template over the file"
metadata:
  type: feedback
---

To add one Story to an epic that already exists, do not run `bmad-create-epics-and-stories` or `bmad-correct-course`. The first is a greenfield ceremony whose step 1 copies the whole epics template over `{planning_artifacts}/epics.md`, destroying every epic already there; the second produces a `sprint-change-proposal-<date>.md` document, not a Story, a story spec or a ledger row.

**Why:** found 2026-08-31 adding scribe Story 6.3 beside 6.1 and 6.2; re-read on 2026-12-02 in `.claude/skills/bmad-create-epics-and-stories/steps/step-01-validate-prerequisites.md` (§ 7, "Copy the entire template") and `.claude/skills/bmad-correct-course/SKILL.md` (`default_output_file`). Neither skill has a guard for an existing file.

**How to apply:** hand-author the Story, as AGENTS.md *Dream-first workflow* item 5 allows: read the nearest sibling's `### Story N.M` block and story spec in full and mirror their exact structure, then reflect it in the ledger through the Tier-3 feed and `sprint-ledger-sync`. Keep `bmad-create-epics-and-stories` for a project's first `epics.md` and `bmad-correct-course` for an in-flight sprint problem that needs a proposal.
