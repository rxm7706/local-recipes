---
name: "bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil"
description: "BMAD v7 is installed: read the snapshot's card and its 2026-12-16 addendum; an upgrade goes through steward only"
metadata:
  type: reference
---

BMAD v7 is installed here. Before work that names a BMAD skill, an install or an upgrade, read `.claude/docs/bmad-v7-knowledge-base.md`: its section 12 is the card for agents, and section 15, the addendum of 2026-12-16, says what is installed, by which route and at which refs, as `skills-lock.json` records them.

**Why:** the estate moved to v7 on the execution branch opened 2026-12-11, by the operator's rulings of 2026-12-06 and 2026-12-07 (`docs/dreams/pyforge-steward.md`). This record supersedes `bmad-v7-is-not-installed-here-before-any-work-that-names-v7` (scribe Story 44.10).

**How to apply:** an install, an update or a module change goes only through steward: the setup step from the tracked answers (`pixi run -e pyforge-guild bmad-setup`) and the Skills CLI the locked `bmad-method` package carries; never an unpinned `npx bmad-method`, a bare `bmad setup` or `bmad migrate` in a worktree or a loop home. The installed versions are the estate catalog's (`docs/reference/bmad-estate-llms-full.md`), never typed in a record. The v6 store is archived under each initiative's `archive-v6/`.
