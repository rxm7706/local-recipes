---
title: '44.10: the BMAD v7 snapshot and its pointers say v7 is installed, and the two 6.x files retire'
type: chore
ticket: 10
created: '2026-12-16'
status: done
story: 44-10-the-bmad-v7-snapshot-and-its-pointers-say-v7-is-installed
spec: spec-pyforge-scribe
difficulty: 'easy'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: [".claude/docs/bmad-v7-knowledge-base.md", "docs/reference/agents-md-on-trigger.md", "docs/reference/agent-instruction-notes.md", ".claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md", ".claude/memory/hubs/skills-tooling.md", "archive/.claude/memory/reference/", ".claude/docs/bmad-method-llms-full.txt", ".claude/docs/bmad-skill-customization-mechanics.md", ".claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md", ".claude/memory/feedback/put-run-wide-bmad-skill-facts-in-bmad-custom-toml.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - skills-lock.json
  - docs/governance/bmad-module-set.toml
  - src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml
warnings:
  - >-
    The entry's `after` names Story 44.6, built in this lane and `in-review`, not `done`; the lead session's launch
    message of 2026-12-16 orders the three Stories built in sequence in one worktree.
  - >-
    The launch message holds team memory to the scribe CLI. The CLI captures a record and its hub line; it has no
    verb that edits a record in place or archives one. The new record is captured; the two in-place re-points and the
    archive of the superseded record are texts for the lead, and the archive waits for the operator's yes.
deferred:
  - summary: >-
      Marshal's policy file still lists `.claude/docs/bmad-method-llms-full.txt`, one of the two 6.x files this Story
      retires
    evidence: >-
      2026-12-12, the separate review of Story 44.10. `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml`
      line 279 names the file; the line is marshal's, outside this Story's Surface. Owner: marshal; the review names no
      Story.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:279
    severity: low
  - summary: >-
      The record that BMAD v7 is not installed stays live beside the new record that it is, until the operator answers
      OQ-CAP-38-1; its hub line and the new one stand two lines apart
    evidence: >-
      2026-12-12, the separate review of Story 44.10. `.claude/memory/hubs/skills-tooling.md` line 22 links
      `bmad-v7-is-not-installed-here-before-any-work-that-names-v7` and line 27 links the new
      `bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil`; the scribe CLI has no verb that archives a record.
      Owner: the operator. On the operator's yes, the record moves to `archive/.claude/memory/reference/` and line 22 goes.
    location: .claude/memory/hubs/skills-tooling.md:22
    severity: low
---

<intent-contract>

## Intent

**Problem:** the snapshot's section 12.1 still says v7 is not installed and names the v6 skills; the on-trigger
pitfall *BMAD v7 is not installed here* and the reference record of the same name say so too; two files beside the
snapshot describe the 6.x line, which operator ruling 2026-12-07 (ax), "Retire both (Recommended)", retires, and the
notes page's § *BMAD Method Documentation* points at them.

**Approach:** the snapshot gains one dated addendum below its last section (what is installed, by which route and at
which refs as `skills-lock.json` records them; which body sections the cutover makes history; what the two 6.x files
say that still holds for v7) and one pointer line in section 12.1. The pitfall and its index row say what still holds.
A new reference record, captured with `scribe capture` under the `skills-tooling` hub, supersedes the old one. Both
6.x files are removed with `git rm` in the commit that lands the addendum, and the notes page's lines point at the
addendum. A parity-module test holds that neither file is tracked and that no live instruction line or hub line names
one.

Ledger key: `44-10-the-bmad-v7-snapshot-and-its-pointers-say-v7-is-installed`. Type / Effort / Deps: docs / S / S-44.6
(built in this lane, in review), steward:S-164.1 and 164.3 (done). Flag: none (documentation).

### Readings this Story makes

1. **What still holds of the two 6.x files** is carried into the addendum, as this plan reads ruling (ax) (the body is
   not rewritten). From the customization note: installed skill folders are read-only and updates overwrite them; a
   team override is a sparse `_bmad/custom/<skill>.toml` (a personal one `*.user.toml`, gitignored) that deep-merges
   and cannot delete a base item; no sanctioned mechanism patches an installed skill's step prose. True of 6.x only:
   the estate's in-place edit of an installer-owned step file and steward Story 14.8's three-way reapply. From the
   6.11-era documentation snapshot: the personas, party mode, brainstorming, deep recon, project context and the
   unattended build skill exist in v7 under the names section 12.4 gives; true of 6.x only: its install route, its
   planning chain, `bmad-help` and the `llms-full.txt` format itself.
2. **"Types an installed version."** The pointer line, the pitfall and the new record name no version or ref; the
   addendum names the refs as the lock records them, as the When asks.
3. **Home-directory paths.** The snapshot's body already names `~/.bmad/` and loop-home paths and is not rewritten; the
   addendum and the new record carry none.
4. **The kept-list rows** of the two records in `tests/meta/data/team_memory_retired_names.toml` (Story 44.8's) leave
   with the records' re-pointing, which is the lead's text here, so they stay.

### Living CAP citations

- SCRIBE-CAP-27 (the on-trigger page and the documentation note; realized), SCRIBE-CAP-1 and SCRIBE-CAP-36 (the record
  and its hub line; realized), SCRIBE-CAP-32 bounds it, SCRIBE-CAP-38 names the two 6.x files as retired; no AD moves.

## Boundaries & Constraints

**Always:** the snapshot's body stays byte-identical outside the addendum and the pointer line; the two files leave
in the commit that lands the addendum; team memory moves only through `scribe capture`.

**Never:** edit `AGENTS.md`; archive a record without the operator's yes; type an installed version in an
instruction file or a record.

## Acceptance Criteria

**Given** section 12.1 says v7 is not installed; the on-trigger pitfall and the reference record say so; two 6.x files
sit beside the snapshot and are cited by two notes-page lines and two records
**When** the snapshot gains one dated addendum and one pointer line; the pitfall and its index row say what still
holds; a new record supersedes the old one; what holds of the 6.x files is carried into the addendum; both are
removed; the notes-page lines point at the addendum
**Then** the snapshot's body is byte-identical to `main`'s outside the addendum and the pointer line; no instruction
file and no new record types an installed version; the parity module passes with the pitfall and its index row;
`test_team_memory_index.py` passes with the new record linked from exactly one hub; neither 6.x file is tracked, and no
live line of an instruction file or a hub names one; neither the addendum nor the new record carries a home-directory
path
**And** the two files leave in the same change as the addendum; no record is archived without the operator's yes;
`AGENTS.md` is not changed

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py -q`: exit 0.
- `git diff fa1314b136 -- .claude/docs/bmad-v7-knowledge-base.md` adds only the pointer line and the addendum.
- Both halves of scribe's suite: no failing id that was not failing at the start.

</intent-contract>

## Binding

- Capability: SCRIBE-CAP-27, SCRIBE-CAP-1, SCRIBE-CAP-36, SCRIBE-CAP-38; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, rulings (ax), (bj), (bk); `docs/dreams/pyforge-scribe.md`, the 2026-12-05
  entry on the snapshot.
- Epic: Epic 44, wave 2; branch `v7-w2-scribe-f`.
- Bar: operator ruling (p), 'One bar (Recommended)', as the lead session reads it for converted lanes.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-scribe-f` after Story 44.6: plan `90973d6243` (ready-for-dev), `11a14c4677` (in-progress); guard
`d7e1b27c68`; addendum, pointer line, pitfall, notes lines and the removal of both 6.x files in one commit,
`c7cfcb6b2e`; the record `6a4a47f40e`; the v6-path baseline `b6947fc410`. Evidence under
`/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/` (`red/4410-*`, `4410/`).

**Then, clause by clause.**
- The snapshot's body is byte-identical to `main`'s (`fa1314b136`) outside the addendum and the pointer line:
  `git diff fa1314b136 HEAD --numstat` reads 58 added, 0 removed (one pointer line in section 12.1, the 57-line
  section 15).
- No instruction file and no new record types an installed version: the pointer line, the pitfall, the notes lines and
  the record name none; the addendum names the refs as the lock records them (reading 2).
- The parity module passes with the rewritten pitfall and its index row (`4410/then.log`: 241 passed with the two
  memory tests).
- `test_team_memory_index.py` passes with the new record linked from exactly one hub (`skills-tooling`).
- Neither 6.x file is tracked, and no live line of an instruction file, the on-trigger page, a pointed notes section,
  a per-harness file, a hub or `MEMORY.md` names one: `test_neither_retired_6x_file_is_tracked_or_named_by_a_live_line`,
  red first on the untouched tree with four findings (both files tracked, two notes lines;
  `red/4410-untouched.log`), its mutation cases red with the rule removed (`red/4410-rule-removed.log`). Not met here: a
  live record's rule still names one (below).
- Neither the addendum nor the new record carries a home-directory path (grep of section 15 and the record: none).

**And.** Both files leave in `c7cfcb6b2e`, the commit that lands the addendum. Carried over and left as true of 6.x
only: reading 1, written into section 15.3. No record is archived. `AGENTS.md` is not changed. Story 44.8's kept list
holds no row for the two records on a 6.x file name, so none leaves.

**The bar.** Start of this Story (`642228e6bc`, Story 44.6's final): package 572 passed, 5 skipped, 0 failing; live 391
passed, 1 skipped, 0 failing. Final (`6a4a47f40e`; later commits touch only the v6-path baseline and this plan):
package 572 passed, 5 skipped, 0 failing; live 396 passed, 1 skipped, 0 failing (5 new cases). New failing ids: none.
Repaired: none. `lint-types` 0. Core ratchet 18 passed. Steward ratchet: the same 7 failing ids as at the lane's start,
and no line naming this Story's files beyond Story 44.6's notes-page read. `v6_planning_path_check.py` 0 after
`--prune` removed the two retired files' rows; `ad_citation_check.py` 0.

**Files outside the Surface.** `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` (the
Then names the parity module; the retired-file guard lives there); `scripts/v6_planning_path_baseline.toml` (two
rows pruned by the guard).

**Texts for the lead** (team memory moves only through the scribe CLI, which has no edit or archive verb).
- On the operator's yes (OQ-CAP-38-1): archive `.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md`
  to `archive/.claude/memory/reference/`, and remove its line, `.claude/memory/hubs/skills-tooling.md:22`.
- `.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md:8`: current `-- full detail
  at .claude/docs/bmad-skill-customization-mechanics.md)`; proposed `-- what still holds for v7 is in
  .claude/docs/bmad-v7-knowledge-base.md section 15.3; the 6.x note retired 2026-12-16)`.
- `.claude/memory/feedback/put-run-wide-bmad-skill-facts-in-bmad-custom-toml.md` names the record above, not a 6.x
  file: no change for this Story (its `.claude/skills/` path is Story 44.9's kept row).
- Surface reconcile on scribe's initiative memlog: the Surface paths changed (`.claude/docs/bmad-v7-knowledge-base.md`,
  both pages, `.claude/memory/hubs/skills-tooling.md`, the two removed 6.x files), the new record
  `.claude/memory/reference/bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil.md`, and the two files outside.

**Decisions for the lead.** (1) Keep the superseded record live, linked beside the new one, until the operator answers
(recommended), or ask now. (2) The addendum names the refs from the lock, as the When asks, and the pointer line, the
pitfall and the record name none (recommended).

### Fix after review, 2026-12-16

The review sent the Story back on one finding, F3; it is fixed on `v7-w2-scribe-f` and the Story stays `in-review` for
the narrow re-review. Evidence under `/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/fix/`.

- **F3, a live record's rule line named the retired note.** The "Not met" of the Then above (a live record's rule
  still names a 6.x file) now holds. The lead ruled the edit an in-place pointer edit, which `.claude/memory/README.md`
  allows by hand; it is not an archive and needs no operator list. Fixed in `f13f43f206`: in
  `.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md:8` the pointer `full detail
  at .claude/docs/bmad-skill-customization-mechanics.md)` became `what still holds for v7 is in
  .claude/docs/bmad-v7-knowledge-base.md section 15.3; the 6.x note retired 2026-12-16)`, and nothing else of the
  record changed. The retired-file guard now reads every record under `feedback/`, `project/` and `reference/` as well
  as the index and the hubs (`memory_texts`, with `test_memory_texts_reads_the_index_the_hubs_and_every_record`);
  `test_neither_retired_6x_file_is_tracked_or_named_by_a_live_line` is red on the old line, naming
  `reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md:8` (`f3-red-old-line.log`, exit 1), and
  green after the edit (`f3-green.log`, 175 passed). With `memory_texts` made to skip the record folders, the
  helper's test fails (`f3-mutant-records-unread.log`).
- The second "Texts for the lead" bullet above (that pointer text) is applied and drops out; the first one (archive
  the superseded record and remove `hubs/skills-tooling.md:22`, on the operator's answer to OQ-CAP-38-1) stands.
- The Surface already lists the record; `.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md`
  is the one file the fix moved besides the parity module.

**The bar after the fix** (`/home/rxm7706/.cache/pyforge-wave2-work/lane-scribe-f/fix/final/`). Package half 572 passed, 5 skipped, 0 failing. Live half 403 passed, 1
skipped, 0 failing. New failing ids: none. Core ratchet: 18 passed. Steward ratchet: the same seven failing ids as at
the lane's start (`stew-ratchet.log`). The commands and exit codes of the plan-sensitive checks are in the hand-back.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a0c1d7dd90a4eca6c`), which judged this Story with Story 44.6 on lane `v7-w2-scribe-f`
(`64dc6fbb28..dd204e0b5f`). The first sent this Story back on one finding, F3: the live record
`.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md` still pointed, on line 8, at the retired
customization note, and the retired-file guard read neither that record nor any other record. The lead session had the fix made
on the same lane (`aea4a6c30c91756a0`, `dd204e0b5f..f4600d5233`): an in-place pointer edit of that one line, which the team-memory
README allows by hand and which is not an archive, and a guard that reads the index, the hubs and every record. The narrow
re-review passed it, so `review_loop_iteration` is 2.

Measures, as the reviewer took them. The snapshot's body is unchanged outside the addendum and the pointer line (58 lines added, 0
removed), and the addendum matches `skills-lock.json`; no `bmad:context` change. Re-review of the fix: the pointer-only edit is
right; retired names planted in a reference, a feedback and a project record are each named; the mutants that leave the records
unread and the hubs unread are red; scribe's package half 572 passing at both ends, the live half 396 before the fix and 403
after, no failing id; the steward ratchet the same 7 ids.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decision on the superseded record is accepted: it stays live, linked beside the new one, until the operator
   answers OQ-CAP-38-1. The archive of that record and the removal of its hub line (`hubs/skills-tooling.md` line 22) are the
   operator's, since team memory moves only through the scribe CLI, which has no archive verb.
2. The addendum names the refs as `skills-lock.json` records them; the pointer line, the pitfall and the new record name no version
   or ref (the build's second decision, accepted).
3. F3's pointer edit is allowed in place (the lead session's ruling on the fix, recorded in the Result above).
4. The review's D4 (marshal's policy line for the retired `llms-full` file) and D7 (the operator's pair of hub lines) are the two
   entries added to this plan; no capability text moves, so no decision line is written.

Landed on the wave's branch by cherry-pick, with Story 44.6's: lane `v7-w2-scribe-f`, `cbfce457da` (this plan, ready for dev) to
`aa5b20c5bd` (the plan in review), with the fix's commit `f00ea3de41` and the record of the fix in both plans, `c861983900`. At
landing the lead session read scribe's parity, memory and memlog tests at 219 passed, the citation check, the fold script's
repair and the trace clean.

Stays open: two deferral entries (both low); the operator's answer to OQ-CAP-38-1 and the archive it allows. No other
operator-run proof is owed.

## Spec Change Log

- 2026-12-16: minted on branch `v7-w2-scribe-f` from the Story's text in the archived `epics.md`. Status `draft`, then
  `ready-for-dev` with the readings above.
- 2026-12-16: `in-progress`; the parity module's retired-file test is written red first.
- 2026-12-16: `in-review`. Built and committed (`6a4a47f40e`); the Result holds the evidence.
- 2026-12-16: the review sent it back (F3); fixed in `f13f43f206`; `in-review` again for the narrow re-review.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by the
  second; `review_loop_iteration` is 2). Two entries are added (marshal's policy line and the operator's hub lines); the
  Result's last part holds the reviews, the lead session's decisions and what stays open.

## Criteria from v6 epics.md (Story 44.10)

As a session that meets a BMAD name and opens the snapshot,
I want its card, the on-trigger pitfall and the team-memory record to say that v7 is the installed line, and the two files that describe the 6.x line gone,
So that I use the v7 names and stop treating them as a warning.

**Type:** docs • **Effort:** S • **Deps:** S-44.6, steward:S-164.1, steward:S-164.3 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (the on-trigger page and the documentation note; realized, no text change), SCRIBE-CAP-1 and SCRIBE-CAP-36 (the record and its hub line; realized); SCRIBE-CAP-32 bounds it (no estate fact is typed); SCRIBE-CAP-38 names the two 6.x files as retired (amended 2026-12-07); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `.claude/docs/bmad-v7-knowledge-base.md`, `docs/reference/agents-md-on-trigger.md`, `docs/reference/agent-instruction-notes.md`, `.claude/memory/reference/bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md`, `.claude/memory/hubs/skills-tooling.md`, `archive/.claude/memory/reference/` (the superseded record), `.claude/docs/bmad-method-llms-full.txt` and `.claude/docs/bmad-skill-customization-mechanics.md` (both removed), `.claude/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md`, `.claude/memory/feedback/put-run-wide-bmad-skill-facts-in-bmad-custom-toml.md`
**Given** the snapshot's section 12.1 says v7 is not installed and tells an agent to use the v6 skill names; the on-trigger page carries the pitfall "BMAD v7 is not installed here" with its index row; the reference record of the same name is linked from the `skills-tooling` hub; the snapshot is amended only by a dated addendum (the station Dream's entry of 2026-12-05); and two files beside it describe the 6.x line (`bmad-method-llms-full.txt`, `bmad-skill-customization-mechanics.md`), which the operator's ruling of 2026-12-07 (ax), "Retire both (Recommended)", retires. Their live citers, counted that day: two lines of the notes page's section *BMAD Method Documentation*, which a Read-on-trigger row points at, and two team-memory records, one of them linked from the `reference` hub; the snapshot's body names them too
**When** the snapshot gains one dated addendum below its last section (what was installed, by which route and at which refs, as `skills-lock.json` records them, and which body sections the cutover makes history) and one pointer line in section 12.1 that says v7 is installed and names that addendum; the pitfall is rewritten, with its index row, to what still holds (an upgrade goes through steward; where the v6 store is archived); the record is superseded by a new reference record under the `skills-tooling` hub, the old one archived on the operator's yes; what the two 6.x files say that still holds for v7 is carried into the snapshot's dated addendum (this plan's reading of the text under (ax), which the operator has not confirmed: the snapshot's body is not rewritten, so the addendum is where it is folded); both files are then removed with `git rm`; and the two notes-page lines and the two records are re-pointed to that addendum, a record by an edit in place where only its pointer moves
**Then** the snapshot's body is byte-identical to `main`'s outside the addendum and the one pointer line; no instruction file and no record types an installed version, which the estate catalog holds; the parity module passes with the pitfall and its index row; `test_team_memory_index.py` passes with the new record linked from exactly one hub; neither 6.x file is tracked, and no live line of an instruction file, of a hub or of a live record's rule or *How to apply* names one; and neither the snapshot nor the record carries a home-directory path
**And** the two 6.x files are removed in the same change that lands the addendum, and the Story's evidence lists what was carried over and what was left as true of 6.x only; no record is archived without the operator's yes in the session (the Spec memlog's question OQ-CAP-38-1); if Story 44.8 has landed, the kept-list rows of the two records leave with their re-pointing; the root `AGENTS.md` is not changed by this Story, its Read-on-trigger row still pointing at the notes page's section
**Status:** backlog (released by the operator on 2026-12-11; Story 44.10 also waits on Story 44.6 and steward Stories 164.1 and 164.3)

