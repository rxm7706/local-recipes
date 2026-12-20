---
title: '165.6: atlas, mason and warden read the ticket tree: tests, skills and personas'
type: chore
ticket: 6
created: '2026-12-12'
status: done
story: 165-6-atlas-mason-and-warden-read-the-ticket-tree-tests-skills-and-personas
spec: spec-pyforge-steward
difficulty: 'large'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-atlas/", "src/shared/packages/pyforge-mason/", "src/shared/packages/pyforge-warden/", ".agents/skills/pyforge-atlas/", ".agents/skills/bmad-agent-atlas/", ".agents/skills/pyforge-mason/", ".agents/skills/bmad-agent-mason/", ".agents/skills/pyforge-warden/", ".agents/skills/bmad-agent-warden/", ".agents/skills/conda-forge-expert/", ".agents/skills/mason-environment/", ".agents/skills/mason-package/", ".agents/skills/mason-feedstock-failure-remediation/", ".agents/skills/mason-feedstock-platform-expansion/", ".claude/scripts/conda-forge-expert/README.md", ".github/workflows/pyforge-station-tests.yml", "scripts/v6_planning_path_baseline.toml", "docs/how-to/scan-for-compliance-with-warden.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - scripts/v6_planning_path_check.py
  - scripts/v6_planning_path_baseline.toml
  - .agents/skills/bmad-agent-pm/SKILL.md
warnings: []
deferred:
  - summary: >-
      Atlas's factory-status page still reads the v6 sprint ledger and epics file, which the conversion archived, so
      on the converted tree it shows only its build-stamp row; its port to the ticket tree is not built.
    evidence: |-
      2026-12-16, steward Story 165.6 build. `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py`
      `_default_paths()` names the v6 store; `app.py`, `static_export.py` and five dashboard tests take the two paths as
      parameters. Porting it (read `pyforge.core.ticket_tree.read_statuses(root, "atlas")` and the initiative ticket's
      status, one `planning_root` parameter, fixtures built with `pyforge.testing_kit.ticket_store`) changes atlas
      source; the six files keep a reason in `scripts/v6_planning_path_baseline.toml` (lines 37 to 41 and 43 of
      `[lane.atlas]`, each reading "waits on the lead's decision"). The lead session decided on 2026-12-16 that the port
      is a new atlas Story, "atlas's factory-status page reads the ticket tree", queued for minting on the execution
      branch at the wave's close; the six reasons are rewritten to name it when it is minted.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py:63
    severity: medium
  - summary: >-
      Atlas's nested AGENTS.md bmad:context block still names the v6 SPEC.md path; the block is bmad-project-context's
      to refresh, an attended interview, so it was not refreshed here.
    evidence: |-
      2026-12-16, steward Story 165.6 build. `src/shared/packages/pyforge-atlas/AGENTS.md` line 13 names the archived
      Spec's v6 path inside the block; both markers are intact. The skill (`.agents/skills/bmad-project-context/SKILL.md`)
      interviews the user and shows its ledger for approval, which an unattended session cannot answer.
    location: src/shared/packages/pyforge-atlas/AGENTS.md:13
    severity: low
  - summary: >-
      The compiled station skills pyforge-atlas, pyforge-mason and pyforge-warden (and cf-atlas-legacy) still cite the
      station contract or the CFE scripts by their old paths, and the root AGENTS.md SKF block rows name the harness
      link; each moves only by an attended Skill Forge rebuild and skf-export-skill.
    evidence: |-
      2026-12-16, steward Story 165.6 build. The briefs (`.agents/skills/pyforge-atlas/skill-brief.yaml` and its two
      siblings) now cite the contract in each initiative; the compiled `0.1.x` folders and
      `.agents/skills/cf-atlas-legacy/8.78.0/cf-atlas-legacy/provenance-map.json` are Skill Forge output, kept with a
      reason in `scripts/v6_planning_path_baseline.toml`.
    location: .agents/skills/pyforge-warden/skill-brief.yaml:12
    severity: low
  - summary: >-
      Atlas's planning-record test reads the ticket tree and the git history from the repository root, a root handoff that
      the atlas live job's path filter does not name; the derivation of the filter is blind to a
      `planning_store.initiative_dir` read, so the filter's rows for the three initiatives are kept by hand
    evidence: >-
      2026-12-12, the separate review of Story 165.6. `src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py`
      calls `ticket_tree.read_statuses(_repo_root(), "atlas")` and runs `git log` and `git show` at the root; steward's
      trigger-map test lists it as a root handoff in its failure output, and `.github/workflows/pyforge-station-tests.yml`
      does not name it. Owner: the wave's integration change (the lead session's), which adds the atlas_live root handoff.
    location: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:176
    severity: medium
  - summary: >-
      In a shallow clone the planning-record test's history read skips the whole test at the first citation of a removed
      file, so the citations after it are not read there
    evidence: >-
      2026-12-12, the narrow re-review of Story 165.6's fix. `_cited_line_count` calls `pytest.skip` when
      `git rev-parse --is-shallow-repository` prints `true`; the second skip, in
      `test_a_citation_of_a_file_never_tracked_is_missing`, is honest. No owner is named.
    location: src/shared/packages/pyforge-atlas/tests/meta/test_planning_record.py:285
    severity: low
---

# 165.6: atlas, mason and warden read the ticket tree: tests, skills and personas

<intent-contract>

## Intent

**Problem:** atlas, mason and warden have no Epic of their own for the move. Their tests read the contract and
companions at the v6 store paths the conversion and the fold removed (atlas 28, mason 22, warden 90 ids fail in the
live halves at the start), their personas load `_bmad/bmm/config.yaml` (gone since Story 164.2) and call
`resolve_customization` with the v6 command line, their tests and skills name skills under `.claude/skills/` (a link
since Story 164.9), and the guard of Story 165.4 lists 127 files of the three lanes.

**Approach:** each test reaches its station's contract, companions and capability lines through
`pyforge.core.planning_store.initiative_dir`; each skill path names the real tree, `.agents/skills/<name>`; each
persona's customization call and configuration load are the ones v7's installed personas use; each re-pointed file's
baseline entry is removed (`--prune`), and an entry that stays carries its written reason.

Ledger key: `165-6-atlas-mason-and-warden-read-the-ticket-tree-tests-skills-and-personas`. Type / Effort / Deps:
chore / L / S-165.4, S-164.7, S-164.9, marshal:S-139.1. Flag: none (`type: chore`).

### Readings this Story makes

1. **The contract and its companions** are read from the station's initiative folder
   (`planning_store.initiative_dir(root, "<station>") / "contract.md"`, and so on); the capabilities a test checks are
   the initiative ticket's `- <PREFIX>-CAP-<n>:` lines (the live record after the fold), never the archived `SPEC.md`.
2. **A skill path** names the real tree, `.agents/skills/<name>`; the repository root is the folder holding
   `pixi.toml` and `.agents/skills`. A line that must read a harness folder's link says so in a comment.
3. **A persona's v7 lines** are those of v7's installed personas (`.agents/skills/bmad-agent-pm/SKILL.md`):
   `uv run "{project-root}/_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root
   "{project-root}" --key agent` and `uv run "{project-root}/_bmad/scripts/resolve_config.py" --project-root
   "{project-root}" --key ...`; the persona meta-tests assert both and that `_bmad/bmm/config.yaml` is not named.
4. **A compiled station skill** (`pyforge-<station>/<version>/`) and `cf-atlas-legacy` are Skill Forge output; their
   text moves only by a rebuild from the brief, so this Story changes the briefs and names each compiled skill for an
   attended rebuild (and its root `AGENTS.md` row for `skf-export-skill`); their baseline entries carry that reason.

### Living CAP citations

- STEWRD-CAP-197; FR-71. No capability of ATLAS, MASON or WARDEN is minted or amended.

## Boundaries & Constraints

**Always:**
- Each new or restated test red first (on the untouched tree or a planted input), its log in the lane's scratch folder.
- Reach the store through `pyforge.core.planning_store`; no store literal in a package file.

**Never:**
- Never edit a `SPEC.md`, memlog, initiative ticket, ledger, `tickets.toml`, the capability id map, another lane's
  baseline group, `test_station_tests_trigger_map.py` or another station's file.
- Never hand-edit Skill Forge output or the `bmad:context` block; never skip, xfail or delete a test.

## Acceptance Criteria

The Given / When / Then / And of `### Story 165.6:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`.

**Commands (each verdict read from its exit code):**

- Both halves of the atlas, mason and warden suites, each pytest call by hand in its own environment, with JUnit
  reports: no failing id that did not fail at `cf970d93ac`; the ids this Story repairs listed.
- Both halves of steward's suite in `pyforge-steward`: no new failing id.
- `pixi run --frozen -e pyforge-guild v6-planning-path-check` exits 0; `test-ci-meta`, `lint-types`,
  `skill-lock-check` exit 0 or fail only on ids that failed at the start and that another Story repairs.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-197; FR-71.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-h`, start commit `cf970d93ac`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-steward-h` from `cf970d93ac`; status `in-review`. The lead's separate review judges it.

**What changed** (commits after the plan's two):

- Personas (`2fe49c2cd5`): `.agents/skills/bmad-agent-{atlas,mason,warden}/SKILL.md` call
  `resolve_customization.py` with `--project-root` and load configuration through `_bmad/scripts/resolve_config.py`
  (the form of v7's installed personas, `.agents/skills/bmad-agent-pm/SKILL.md`); the consulted skill, the
  `customize.toml` facts and the golden transcripts name `.agents/skills/`. Each persona meta-test gains
  `test_live_persona_activation_is_v7` and the planted `test_v6_activation_text_is_named`.
- Warden (`8fecd682db`): the contract, proof-map and capability tests read warden's initiative through
  `pyforge.core.planning_store`; the Spec's capabilities are the initiative ticket's `WARDEN-CAP-n` lines; the
  governing Specs come from each initiative ticket's `surface:` keyed by `docs/foundry/capability-id-map.yaml`.
- Atlas (`5a1aedbdb7`, `8a2cc0b9a1`): the contract, catalog and planning-record tests and the dashboard-controls test
  read the initiative through the resolver (the controls module had skipped itself; its 42 tests run again). Reading
  1 of this plan: the epics-versus-ledger pair now holds each converted Story to one ticket with a status; the
  design-thinking test holds the retired skill and its override gone together; a closed deferral's citation of a file
  the move removed resolves in the tree before that commit.
- Mason (`d3ebc58bd8`): the public-contract test reads the contract through the resolver.
- Skill paths (`4f365d497e`, `2a5e1156b2`, `f7f5733be0`): the tests of the three packages and the four mason skills
  name `.agents/skills/`; the three skill briefs cite the contract in each initiative; mason's last-diagnose guard
  takes `cfe_surface`; warden's live-tree scan counts an `.agents/` literal. Mason's skill test reads the CFE
  `SKILL.md` through the harness link on purpose (steward's trigger-map tests mutate mason's live job around it).
- CFE (`ab55131320`, `retro(cfe):` v8.110.2): the live text, automation and tests name the real tree; the retired-id
  guard scans the program store (repairs `test_scan_set_resolves_and_has_not_rotted`).
- Text (`a92dd0dbc9`), workflow (`b229015491`), baseline (`ea19542cc1`), lint (`60dbba6d88`); warden's how-to edit
  was withdrawn (`a25f2409a2`) because its baseline entry is doctor's group.

**Not built** (each a `deferred:` entry): atlas's factory-status page port to the ticket tree (six files keep a
reason in the baseline); the attended refresh of atlas's nested `AGENTS.md` block by `bmad-project-context`; the
attended Skill Forge rebuilds of `pyforge-atlas`, `pyforge-mason`, `pyforge-warden` and `cf-atlas-legacy`, and the
SKF block rows through `skf-export-skill`; warden's how-to.

**Baseline** (`scripts/v6_planning_path_baseline.toml`): atlas 37 → 23, mason 54 → 21, warden 36 → 20 entries, every
remaining entry with its written reason; no other group touched. `v6-planning-path-check` exits 0.

**Bar** (start `cf970d93ac`, final `f7f5733be0`; JUnit ids under the lane's folder `bar/start` and `bar/final2`):
atlas package half exit 0 (3,069 and 58 tests; the skips are `test_emit_range`, `test_wasm_smoke` and others this
Story did not touch) and live half exit 0 (383, 164 and 103; 0 skipped; 28 repaired); mason both halves exit 0 (22
repaired); warden both halves exit 0 (90 repaired); steward package half the start's 1 id, live half 99 of the start's
100 ids (the other is `test_estate_realize`'s, not this Story's), no new id. Core's ratchet 18 passed; the trigger-map
test's 8 failing ids are the start's (its handoff list now also names `test_planning_record.py`, for the lead); the
store guard fails as at the start; `v6-planning-path-check`, `lint-types`, `skill-lock-check` and
`steward-share-tree-test` exit 0; `test-ci-meta` 7 of the start's 8 ids, one repaired.

### Fix after review, 2026-12-16

The separate review (`a6932c2dac8c2847f`) sent the Story back (2): two findings in the atlas planning-record test and
a list of lows. The lead's decision of the same day is the list below; a fix session on this lane made it in six
commits on top of `0f7ec57c30`, each one concern. Status stays `in-review`; the narrow re-review is the reviewer's.

- **F1, the converted-ticket test could not fail** (`18e74072c4`, `tests/meta/test_planning_record.py`). Its
  `if not row.status` clause was dead (`ticket_tree.read_statuses` always fills a status), so removing a plan's status
  line, or deleting a Story from a `tickets.toml`, left it green. It is replaced by three conserved facts, each with a
  planted failure: the `### Story N.M:` headings of atlas's archived v6 epics file are the converted `v6_key` `N-M`
  prefixes one for one (182 = 182; `test_the_stories_of_v6_epics_are_the_converted_tickets_one_for_one`); each Story
  the archived v6 sprint ledger held `done` is a ticket that still reads `done`
  (`test_a_story_v6_closed_still_reads_done`, 176 Stories); and each converted plan writes the status the tree reads
  from it (`test_a_converted_plan_writes_the_status_the_tree_reads`; a plan with no status line reads `backlog`). Red
  first: with the three helpers stubbed to return nothing, the three planted tests fail
  (`fix/red/f1-stub.log`), and with them in place 7 pass (`f1-real.log`). The review's two mutants, on a scratch clone
  of the committed tree: a status line removed from a done plan turns 3 tests red, the ledger test, its planted twin and the plan-status
  test (`f1-mutant-A-status-line.log`); a Story's entry deleted from an atlas `tickets.toml` turns 4 red, the id test and the
  ledger test with their planted twins (`f1-mutant-B-story-deleted.log`). The test names the archived files, so
  `scripts/v6_planning_path_baseline.toml` gains the file's entry with its reason (`2a313bc53f`).
- **F2, the removed-file citation read fails on CI's two-commit checkout** (`c34077b852`). In the removed-file branch of
  `_cited_line_count` the test now calls `pytest.skip` when `git rev-parse --is-shallow-repository` prints `true`.
  Red first: in a `--depth 2` clone the file had 1 failure, `test_closed_deferred_verified_citations_resolve_to_real_lines`
  (`f2-shallow-before.log`). After the fix, in a `--depth 2` clone the atlas live half (the same two calls as the bar:
  unit and meta, then the rest) has 0 failures: 355 and 164 passed, 32 skipped, of which 2 are this file's
  (`fix/shallow-live/`; the other 30 are `git-pkgs` not on the clone run's PATH and a testing-kit ref guard, neither
  this Story's). The second skip is `test_a_citation_of_a_file_never_tracked_is_missing`: a shallow clone cannot tell a
  file never tracked from one whose removal is not fetched, and it reaches the same branch. In the full worktree both
  run and pass, 0 skips (atlas live half 387 and 166 tests, 0 skipped).
- **Baseline reasons** (`7d9f6b66ff`). The eight `context-snippet.md` entries that carried the "cites the station contract
  by its v6 path" reason (`pyforge-atlas` 0.1.0 and 0.1.1, `pyforge-mason` 0.1.0 to 0.1.2, `pyforge-warden` 0.1.0 to
  0.1.2) now say the snippet names the skill's root through the harness link (`.claude/skills/pyforge-<station>/`); the
  three `pyforge-mason` `SKILL.md` entries also say they cite the conda-forge-expert skill through that link. The review
  counted twelve snippet entries; the baseline holds eight with that reason (the other thirty-six snippet entries belong to
  the doctor, herald, marshal, scribe and steward groups, with empty reasons this Story does not own), so eleven entries
  moved. Checked by reading which of the guard's kinds each file hits.
- **Warden how-to** (`a3d8a59596`). Lines 5 and 141 of `docs/how-to/scan-for-compliance-with-warden.md` name
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md`, and `verified:` is today's date (the
  lead's text). The guard no longer names the page, so its `[lane.doctor]` entry is removed; the page's deferral in this
  plan's frontmatter is removed with it.
- **Dashboard controls** (`7be4227dae`, `tests/integration/dashboard/test_dashboard_controls.py`). The module-level skip
  that hid all 42 tests when `DESIGN.md` was not reachable is gone: the module collects with no pages, and
  `test_design_md_is_reachable_in_the_live_half` fails naming the missing path, with
  `test_a_missing_design_md_fails_naming_its_path` as its planted check. The module is `live_tree`, so an exported package
  copy's half still deselects it. Red first: with `DESIGN.md` out of reach, the old file reports 1 skipped module and exits
  5 (`f5-nodesign-old.log`), the new one fails naming the path (`f5-nodesign-new.log`); on the real tree its 44 tests
  pass (`f5-real-realtree.log`).

**The other red `test-ci-meta` ids, and the Story that repairs each** (the same 7 as at `0f7ec57c30`; none is this Story's):

- `test_bmad_artifacts_integrity` (`[pin-missing]` on marshal's planning documents): doctor Story 83.8, whose Then names this
  test and the fourteen `pin-missing` findings.
- `test_forward_dependency_check.py::test_atlas_parses_and_is_not_silently_clean` and
  `::test_marshals_three_known_forward_deps_are_still_found` (atlas parses 0 stories): doctor Story 83.2, which moves
  `forward-dependency` to the ticket tree's `after` lists.
- `test_spec_surface_check_green`: doctor Story 83.4, whose Then is `spec-surface-check` exiting 0 after the one stamp.
- `test_dashboard_resolve_project.py::test_backward_compat_attributes_present_for_doctor_pin` and
  `::test_project_sources_is_derived_and_non_empty` (`PROJECT_SOURCES` is `{}`): no Story's text names these two. Marshal
  Story 139.14's deferral (`scripts/fleet_scan.py:211`) says `resolve_project` and `PROJECT_SOURCES` retire with the Stories that
  move their callers, marshal 139.6, doctor 83.10 and herald 74.3; doctor 83.10 moves the caller that matters here
  (`sources/board.py`'s reach of `scan_projects`), so it is named here, for the lead to confirm.
- `test_repo_bmad_loop_skills_match_installed_package` (the repo's `bmad-loop-*` skill folders differ from the installed
  package's): no owner yet; queued for the wave close's planning step.

**Bar on the fix** (start `0f7ec57c30`, final `2a313bc53f`, ids under the lane's `fix/bar/final`, compared with
`bar/final2`): atlas package half exit 0 (3,069 and 58 tests; 19 skips as at the start, and 5 where the start had 6, the
dashboard-controls module no longer skipping itself) and live half exit 0
(387, 166 and 103 tests; 0 skipped; the 6 new ids replace 2, the 2 new dashboard ids are added); mason both halves exit 0;
warden both halves exit 0; `v6-planning-path-check`, `lint-types`, `skill-lock-check` and `steward-share-tree-test` exit 0;
core's ratchet 18 passed; the trigger-map test fails the same 8 ids as the start and as `0f7ec57c30` (it still names
`test_planning_record.py` as a root handoff, the lead's); the store guard fails the same 1 id; `test-ci-meta` the same 7 ids.

**Texts for the lead: nine capability lines that name `.claude/skills/`** (listed, not rewritten: an initiative ticket's
requirement lines are the lead's). Line numbers are those of the tracked file at `2a313bc53f`. Each takes the swap
`.claude/skills/` to `.agents/skills/` (the harness folder holds a link to the real folder), except where noted.

- `initiative-pyforge-atlas/initiative-pyforge-atlas.md:144`, ATLAS-CAP-35: "`.claude/skills/conda-forge-expert/reference/atlas-phase-engineering.md`".
- `:145`, ATLAS-CAP-36: "default the repo's `.claude/skills/conda-forge-expert/data`" (the same line's
  `.claude/scripts/conda-forge-expert/env_inspect.py` is a real folder and stays).
- `:179`, ATLAS-CAP-70: "before any of it lands in `.claude/skills/`".
- `initiative-pyforge-mason/initiative-pyforge-mason.md:114`, MASON-CAP-14: "the live skill (`.claude/skills/conda-forge-expert/`)".
- `:121`, MASON-CAP-21: "`.claude/skills/conda-forge-expert/config/failure-catalog.yaml`".
- `:124`, MASON-CAP-24: "`.claude/skills/conda-forge-expert/scripts/conda_forge_atlas.py`".
- `:125`, MASON-CAP-25: "`.claude/skills/conda-forge-expert/reference/mcp-tools.md`" (`.claude/tools/conda_forge_server.py` stays).
- `:126`, MASON-CAP-26: "The retro edits `.claude/skills/conda-forge-expert/`".
- `:129`, MASON-CAP-29: five names: `.claude/skills/pyforge-mason/active/pyforge-mason/SKILL.md` (a plain swap: `.agents/skills/pyforge-mason/active` is a link
  to the current version folder, `0.1.2`, so the path exists), `.claude/skills/conda-forge-expert/`,
  `.claude/skills/pyforge-mason/` twice (the SKF block's `root:` entry, which `AGENTS.md` keeps until the attended rebuild,
  and the version-nested comparison) and `.claude/skills/bmad-agent-mason/transcripts/mason-doctor-e2e.json`.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a6932c2dac8c2847f`). The first, on lane `v7-w2-steward-h`
(`cf970d93ac..0f7ec57c30`), sent the Story back on two findings. F1: atlas's
`test_every_converted_story_is_one_ticket_with_a_status` could not fail on its name, since its `if not row.status` clause
was dead (core's reader always fills a status) and two mutants (a status line removed, a Story deleted from a
`tickets.toml`) passed. F2: the `git log` and `git show` fallback in `_cited_line_count` failed in CI's two-commit
checkout. The lead session had the fix made on the same lane by a fix session (`a00770b3d63124ba9`,
`0f7ec57c30..accf02e8ad`, six commits): F1 and F2, the imprecise baseline reasons, the repairing Story of each other red
test, a dashboard-controls test that fails when `DESIGN.md` is missing instead of skipping its 42 tests, and the warden
how-to. The narrow re-review passed it, so `review_loop_iteration` is 2.

Measures, as the reviewers took them. First round: the 28 atlas, 21 (22) mason and 90 warden live repairs are re-points
or derivations, with no test weakened beyond F1; the personas, the design-thinking test (decision 4), the `retro(cfe):`
commit and the workflow rows are sound; the baseline's 64 entries each carry a reason; about 20 mutants; the atlas, mason
and warden suites exit 0; steward package half 1 failing id and live half 99, no new id; the ratchets and gates the same.
Re-review: the F1 mutants A (status line removed) 3 red, B (Story deleted) 4, C (`v6_key` doubled) 4 and D (a done Story
reopened) 2; the atlas live half in a depth-2 clone has 0 failures and its second skip is honest; the dashboard-controls
test fails loudly without `DESIGN.md`; the guard is ok; the fixer was right on the review's count of twelve snippet
entries (the baseline held eight with that reason, and the three mason `SKILL.md` entries make eleven).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Atlas's factory-status page port is a new atlas Story, 'atlas's factory-status page reads the ticket tree', queued for
   minting on the execution branch at the wave's close; its six baseline entries keep a written reason (to be rewritten to
   name the Story).
2. This Story's Then reads as Story 165.5's: no baseline entry without a written reason. It is accepted for the reasons
   listed. The attended `bmad-project-context` refresh of atlas's nested `AGENTS.md` block, the Skill Forge rebuilds of
   the three station skills and `cf-atlas-legacy`, and the root `AGENTS.md` SKF rows go on the operator's list: that skill
   asks its user to approve each write, and a Skill Forge compile is the operator's.
3. Mason's deliberate read of the conda-forge-expert skill through the harness link stays (steward's trigger-map tests
   mutate mason's live job around it); the review found the decision correct.
4. The two restated atlas tests (the epics-versus-ledger pair and the design-thinking test) are accepted, since the
   review agreed.
5. The warden how-to text is applied (its lines 5 and 141 name `initiative-pyforge-warden/contract.md`, and its entry is out
   of `[lane.doctor]`).
6. Nine requirement lines that name `.claude/skills/` are rendered by this close, each with the swap to `.agents/skills/`
   the build proposed (ATLAS-CAP-35, ATLAS-CAP-36 and ATLAS-CAP-70 on atlas's initiative; MASON-CAP-14, MASON-CAP-21,
   MASON-CAP-24, MASON-CAP-25, MASON-CAP-26 and MASON-CAP-29 on mason's), recorded by a decision line on each initiative's
   memlog. The review named the nine lines and disputed none of the swaps. MASON-CAP-29 takes the plain swap in all five
   of its names: the build's proposal, that the station skill has no `active` link, is false (the re-review read
   `.agents/skills/pyforge-mason/active` pointing at `0.1.2`), and the plan's sentence is corrected above.
7. The owner of `test_dashboard_resolve_project.py::test_backward_compat_attributes_present_for_doctor_pin` and
   `::test_project_sources_is_derived_and_non_empty` is not established: the build names doctor Story 83.10 on the strength
   of marshal Story 139.14's deferral, which says `resolve_project` and `PROJECT_SOURCES` retire with marshal 139.6, doctor
   83.10 and herald 74.3; the plan says no Story's text names them, and the re-review did not establish 83.10 as the
   owner. Doctor Story 83.10 is `done` and `resolve_project` is still defined at `scripts/fleet_scan.py:213`; the lead
   session confirms the owner. The other red `test-ci-meta` ids keep the owners the fix named (doctor Stories 83.8, 83.2
   and 83.4), and `test_repo_bmad_loop_skills_match_installed_package` has no owner, queued for the
   wave close's planning step.
8. Surface reconcile lines for the stations this Story re-pointed are on the memlogs of atlas, mason and warden, and its
   own event is on steward's.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-h`, 24 picks, `306fab6f85` (the plan, ready for dev) to
`a7b6b14148` (the plan's record of the fix). At landing the atlas tests passed (122), the mason tests (73) and the warden
tests (174); the citation check, the v6 guard and the repair were clean.

Stays open: five deferral entries in this plan (one medium for the factory-status page, one medium for the atlas_live root
handoff, three low); the new atlas Story's minting; the operator's list of decision 2; the owner of decision 7. No
operator-run proof is owed beyond that list.

## Spec Change Log

- 2026-12-12: written by the build session of lane `steward-h`.
- 2026-12-16: built by lane `steward-h` (resumed after the usage stop) and moved to `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by
  the second; `review_loop_iteration` is 2). Two deferrals are added and one takes the lead session's decision; the nine
  capability lines are rendered; two sentences are corrected; the Result's last part holds the reviews, the lead
  session's decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-70` (FR-71). Restored on the evidence of `archive-v6/epics.md` line 12056, the archived Story 165.6's `**FR/AD:**` field: spec-pyforge-steward CAP-197; FR-71; no capability of `spec-pyforge-atlas`, `spec-pyforge-mason` or `spec-pyforge-warden` is minted or amen
