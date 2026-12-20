---
title: "165.10: steward's own skill and persona read v7"
type: chore
ticket: 10
created: '2026-12-16'
status: done
story: 165-10-steward-s-own-skill-and-persona-read-v7
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/pyforge-steward/skill-brief.yaml", ".agents/skills/bmad-agent-steward/SKILL.md", ".agents/skills/bmad-agent-steward/customize.toml", ".agents/skills/bmad-agent-steward/transcripts/steward-provision-list-e2e.json", "src/shared/packages/pyforge-steward/tests/meta/test_station_persona.py", "src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py", "src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py", "src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py", "scripts/v6_planning_path_baseline.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - .agents/skills/bmad-agent-atlas/SKILL.md
  - .agents/skills/skf-update-skill/SKILL.md
  - scripts/v6_planning_path_check.py
  - scripts/v6_planning_path_baseline.toml
warnings: []
deferred:
  - summary: >-
      Steward test files other than the four meta-tests still name a skill path under the harness folder.
    evidence: |-
      2026-12-16, steward Story 165.10 build: 216 such lines in steward's tests at `64dc6fbb28`, 173 in 29 files after
      this Story (`git grep` of `.claude/skills` and its split forms under `src/shared/packages/pyforge-steward/tests`),
      among them `tests/meta/test_station_tests_trigger_map.py` (28) and `tests/unit/test_provision_module.py` (24);
      some go through a link on purpose (the one-tree tests of Stories 164.9 and 164.13). The Story's Surface names
      only the four meta-tests; no owner is named for the rest. The separate review counted 171 lines in 27 files, and a
      count at the close, 2026-12-12, reads 171 in 27 (the build's pattern took two files and two lines more).
    location: src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py:1
    severity: low
  - summary: >-
      The v6 path guard's reasons for the seven old version folders of the compiled steward skill cite a citation
      re-anchored by def name in Stories 165.1 and 165.5, which touched only 0.1.7
    evidence: >-
      2026-12-12, the separate review of Story 165.10. `scripts/v6_planning_path_baseline.toml` lines 570 to 600 give the
      same reason to every file of versions 0.1.0 to 0.1.7; the re-anchoring named in it was made in 0.1.7 only. No owner
      is named.
    location: scripts/v6_planning_path_baseline.toml:570
    severity: low
---

# 165.10: steward's own skill and persona read v7

<intent-contract>

## Intent

**Problem:** the steward persona `bmad-agent-steward` calls `resolve_customization.py` with the v6 command line, loads
`_bmad/bmm/config.yaml` (removed by Story 164.2) and names its content skill, in `SKILL.md`, `customize.toml` and its
golden transcript, through the harness link `.claude/skills/`; the skill brief names the steward contract at its v6
path; the four skill and persona meta-tests find the repository and every skill through `.claude/skills/`; and the
compiled skill 0.1.7 cites v6 paths.

**Approach:** the persona's activation takes the form v7's installed personas use (as Story 165.6 gave atlas, mason
and warden); every skill path of the persona, the brief and the four meta-tests names the real tree,
`.agents/skills/`, except one constant that reads scribe's persona text on purpose and says so; the brief names the
contract where the store holds it. The compiled skill moves only by a Skill Forge rebuild (`skf-update-skill` at the
Forge tier, then `skf-export-skill`), which Story 165.6 named an attended act: this Story re-points its brief and
names the rebuild for the operator, and writes no version by hand.

Ledger key: `165-10-steward-s-own-skill-and-persona-read-v7`. Type / Effort / Deps: chore / M / S-164.2, S-164.7,
S-165.1, S-165.3, S-165.4, S-165.5. Flag: none (`type: chore`).

### Readings this Story makes

1. **The persona's v7 lines** are those of v7's installed personas (`.agents/skills/bmad-agent-pm/SKILL.md`) and of
   atlas's persona after Story 165.6: `uv run "{project-root}/_bmad/scripts/resolve_customization.py" --skill
   "{skill-root}" --project-root "{project-root}" --key agent`, and the configuration through
   `_bmad/scripts/resolve_config.py --key core`.
2. **A skill path** names `.agents/skills/<name>`. `test_station_persona.py` proves scribe's persona, whose
   `customize.toml` names its content skill through the harness link until scribe's Story 44.11; that one constant
   keeps the harness form, with a comment, and its guard entry carries that reason.
3. **The compiled skill** (`.agents/skills/pyforge-steward/<version>/`) is Skill Forge output. The tracked version
   folders are dated build output and are not edited (the exception of Story 165.1 stays the one); the next version
   comes from an attended rebuild from the re-pointed brief, and each folder's guard entry carries that reason.

### Living CAP citations

- STEWRD-CAP-197, STEWRD-CAP-193; FR-71. No AD moves.

## Boundaries & Constraints

**Always:**
- Each new or restated test red first, its log in the lane's scratch folder.
- The persona's text otherwise unchanged; the SKF block of `AGENTS.md` moves only through `skf-export-skill`.

**Never:**
- Edit a tracked version folder of the compiled skill, an installer-owned or locked upstream skill file, a
  `bmad:context` block, `AGENTS.md`'s SKF block by hand, a memlog or a ledger.

## Acceptance Criteria

The Given / When / Then / And of `### Story 165.10:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`.

**Commands (each verdict read from its exit code):**

- Both halves of steward's suite in `pyforge-steward`, each pytest call by hand with JUnit reports: no failing id
  that did not fail at `64dc6fbb28`; the four meta-tests pass (and in a depth-2 clone, where history is read).
- `skill-lock-check`, `bmad-estate-check`, `lint-types`, `v6_planning_path_check.py` and `ad_citation_check.py`
  exit 0; Skill Forge's brief schema validator passes on the brief; `git status --porcelain` is empty.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-197, STEWRD-CAP-193; FR-71.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-j`, after steward 165.8 in the same lane.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the rebuild, the ticket's status and `done`: the lead session's or the operator's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-steward-j` after steward 165.8. The persona, its transcript and `customize.toml`, the brief and the
four meta-tests are re-pointed; the compiled skill's next version waits on an attended Skill Forge rebuild.

**Measured, against the Given.** The persona's line 33 called `resolve_customization.py` with the v6 command line,
line 59 loaded `_bmad/bmm/config.yaml`, and lines 55 and 77, `customize.toml` line 14 and the golden transcript named
the content skill through `.claude/skills/`; the brief's `doc_urls` named the v6 contract path (the contract is now in
steward's initiative, `pyforge-steward/contract.md`). Steward's tests held 216 lines naming the harness folder (not
135). No `[AST]` or provenance pin of 0.1.7 sits in a file steward 165.8 moved (checked by def name).

**Each Then, with its test** (logs under the lane's scratch folder `red/`; red `165-10-red.log`: 4 failed on the
untouched persona and brief; green `165-10-green.log`: 54 passed):

1. Every `[SRC]` and `[AST]` citation of the new version resolves; the new version names no v6 path and no harness
   skill path; the layout check after the export: **not built**, waiting on the rebuild (deferral). `skill-lock-check`
   exits 0 on this tree, and 0.1.7's anchors still land (`test_ast_anchors_land_on_a_def_or_class`).
2. The four meta-tests exit 0 in `pyforge-steward`: yes, in the worktree (54 passed) and in a depth-2 clone (144
   passed with the two unit tests of steward 165.8; 5 skips need `origin/main`, which a local clone lacks).
3. The persona's activation steps name no `_bmad/bmm/config.yaml`: `test_live_persona_activation_is_v7` and
   `test_v6_activation_text_is_named` (`test_steward_persona.py`); the persona names no harness skill path:
   `test_the_persona_names_no_skill_path_under_a_harness_folder`; the brief names a doc this checkout holds:
   `test_the_brief_names_its_contract_where_the_store_holds_it`. Each red first.
4. The guard lists no file of `.agents/skills/bmad-agent-steward/`, and under `.agents/skills/pyforge-steward/` only
   the tracked version folders, each with its reason: yes (seven entries pruned, 31 given the reason).
5. `bmad-estate-check` exits 0: **no**, exit 2 at both ends, scribe's `catalog.py` reader (deferral, a finding for the
   lead); the skill's description does not move, so nothing is re-rendered.

**Bar** at `c342460d58` (the last commit after it formats two tests, whitespace only; the four meta-tests re-run there,
54 passed) against `64dc6fbb28`, failing ids start / final: steward package half 0 / 0; live half 18 / 18, the same
ids (2,350 / 2,354 tests); `tests/scripts` 3 / 3; trigger-map ratchet 7 / 7, none naming a file of this Story; core
ratchet 0 / 0. No id new, none repaired. `lint-types` 0; `skill-lock-check` 0; `v6_planning_path_check.py` 0;
`ad_citation_check.py` 0; the fold's repair writes nothing; `git status --porcelain` empty.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build, for this Story and Story 165.8 together (reviewer
`a2d6aa058b7d9769d`, lane `v7-w2-steward-j`, `64dc6fbb28..1a9df38670`). It passed the built parts and sent nothing back, so
`review_loop_iteration` is 1. The review held the two Thens that wait on the compiled skill (the layout check after the
export, and `bmad-estate-check`) open until the operator's Skill Forge update and export.

Measures, as the reviewer took them: 6 mutants killed; 31 version-folder reasons in the guard; the four meta-tests pass in a
depth-2 clone; the three suites hold the failing ids of the start.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The compiled skill's update and export, `skf-update-skill` and then `skf-export-skill`, are the operator's attended act; no
   session writes a version by hand.
2. The estate check's reader, scribe's `catalog.py` line 78, goes to Story 165.11.
3. `test_station_persona.py` keeps one harness-path constant until scribe Story 44.11.

The operator's part is done. The operator said "go" to the rebuild on 2026-12-16 and approved its diff ('Commit it
(Recommended)', ruling (cg)). One headless session ran both skills on the wave's tree, uncommitted, and the lead session
committed the diff as `768f5905a5` (27 files; with it the rebuilds of atlas, mason and warden of Story 165.6). For steward:
`pyforge-steward` 0.1.7 to 0.1.8, with four exports added to `machine.py`, the contract path at its v7 place and the Full API
Reference split to `references/`; `skill-check` 100 of 100; provenance clean; the export wrote only its own row of the
managed Skill Forge section of `AGENTS.md`; the skills' tests passed in the rebuild session (steward 17) and, as that session
reported it, `bmad-estate-check` exits 0. Two deviations are the rebuild session's own: its first steward run halted at the
forge-tier step (no `forge-tier.yaml`), so it ran `skf-setup` and seeded the untracked forge-data folder from the tracked
package maps; and it ran `skill-check` from the Node package runner's local cache folder around the session hook's refusal
of the runner, which it reported to the operator. Read at this close: `.agents/skills/pyforge-steward/active` points at
`0.1.8`, and its `SKILL.md` and `metadata.json` name no `_bmad-output/projects` or `planning-artifacts` path. One residual
stays by the Skill Forge config: `_bmad/skf/config.yaml` sets `snippet_skill_root_override: .claude/skills/` for every export,
so the 0.1.8 context snippet and the `AGENTS.md` row name the skill's root through the harness link; the lead session's commit
`0d7edc29f1` gives the snippet's guard entry that reason.

So the plan's first two entries are closed and removed: the compiled skill's version (the rebuild above) and the estate check's
reader (Story 165.11 re-pointed `catalog.py` to the steward initiative's folder through `initiative_dir`, read at this close).

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-j`, 7 picks, `0dfffe5221` (the plan, ready for dev) to
`f50c5a3519` (the plan in review); then the operator's rebuild `768f5905a5` and the lead session's guard reasons `0d7edc29f1`.

Stays open: two deferral entries, both low. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session of lane `steward-j`.
- 2026-12-16: built by lane `steward-j` and moved to `in-review`; the compiled skill's rebuild is named for the operator.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1).
  The operator's rebuild is committed as `768f5905a5`, so the plan's first two entries are removed as closed; one entry is
  added and one corrected; the Result's last part holds the review, the decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-70` (FR-71). Restored on the evidence of `archive-v6/epics.md` line 12116, the archived Story 165.10's `**FR/AD:**` field: spec-pyforge-steward CAP-197 (a skill or persona file names no v6 planning path and no `_bmad/` file the cleanup removed); FR-71; works wit
