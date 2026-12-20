---
title: '139.8: the station policy lives in the initiative folder'
type: chore
ticket: 8
created: '2026-12-12'
status: done
story: 139-8-the-station-policy-lives-in-the-initiative-folder
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 3
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/upstream.py", "src/shared/packages/pyforge-marshal/tests/unit/test_policy.py", "src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/meta/", "_bmad-output/policy-defaults.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/marshal-policy.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - scripts/bmad_v7_convert.py
  - docs/governance/bmad-v7-conversion-judgments.toml
  - .agents/skills/pyforge-marshal/SKILL.md
warnings:
  - 'The eight policy files are not edited here: a hand edit of the store is refused by the launch brief, and the rewriting steps of the conversion script are steward Story 164.4''s (its Surface names them). The change is handed to the lead as a patch (Readings, item 6).'
  - 'Steward Story 164.10 is not on this tree, so marshal''s file cannot name the flag-governance Spec in the guild initiative yet (Readings, item 7).'
deferred:
  - summary: >-
      A project slug that names no station keeps the pre-move policy place and fence, so the v6 pattern survives in
      marshal's code for fixture slugs such as `acme`.
    evidence: |-
      2026-12-12, kept by the lead session's answer to this build's question 1. `cli/config.py:487`
      `PROJECT_POLICY_RELPATH = "_bmad-output/projects/{slug}/planning-artifacts/marshal-policy.toml"` and the
      fallback of `project_policy_fence` at `cli/config.py:623` (`root / "_bmad-output" / "projects" / slug`). Making
      every slug go through `initiative_dir` turned 581 tests red against 8, 504 of them on `acme` (measured on the
      lane, reverted). Closes when the drain and policy fixtures move to kit-built stores and both lines go, shown red
      first.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py:487
    severity: low
  - summary: >-
      The glob test counts archived files as matches.
    evidence: |-
      2026-12-12, the separate review of Story 139.8 (D10, low, noted): `matches_a_tracked_file` at line 203 of
      `src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py` counts archived files as matches; the review counted 31 globs.
      The review names no owner Story. Read at the close, 2026-12-12: the function is now `matches_a_tracked_file`
      at line 126 and still takes any tracked path, archived or not.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py:126
    severity: low
  - summary: >-
      Steward's policy still names the guild initiative's seven files in the array of epic 120, where the narrowed lines
      of the other stations name three
    evidence: >-
      2026-12-12, the narrow re-review of the fix of Story 139.8. `initiative-pyforge-steward/marshal-policy.toml` line 1860
      reads `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/**` (7 files) in epic 120's surface; the fix
      narrowed the first guild line of steward and the lines of marshal, doctor, scribe and atlas to the memlog, the
      initiative ticket and the archived flag-governance Spec (3 files), and left this second line, whose Specs are two
      other governance Specs. The review names the steward policy's owner.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/marshal-policy.toml:1860
    severity: low
  - summary: >-
      The glob test finds a memlog glob by its `.memlog.md` ending, so a glob with an odd tail escapes the companion check
    evidence: >-
      2026-12-12, the narrow re-review of the fix of Story 139.8 (the surviving one of 5 mutants: a `.memlog.m?` tail).
      `memlog_lines_reaching_a_companion` in `tests/meta/test_policy_globs_follow_the_store.py` skips any glob that does not
      end in `.memlog.md` (line 212). The review names marshal's tests as the owner.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py:212
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the conversion every station's `marshal-policy.toml` sits in its initiative folder, but marshal still
looks for it at `_bmad-output/projects/{slug}/planning-artifacts/marshal-policy.toml`, fences the gate's policy to
`projects/<slug>/`, derives the default epic surface from `planning-artifacts/specs/**`, reads its upstream register
from the old place. On the converted tree
every station composes bare defaults and the gate has no verify commands.

**Approach:** every one of those answers comes from `pyforge.core.planning_store.initiative_dir` (and the Tier-3 one
from `execution_dir`), with no store literal in marshal. A live-tree test composes all eight stations and holds that
each one's project layer is read; a live-tree test holds every path glob of the eight files against the tracked tree
and reds a glob under a harness folder of links, with shrink-only lists for what may not match yet. The policy files'
own content is handed to the lead as a patch.

Ledger key: `139-8-the-station-policy-lives-in-the-initiative-folder`. Type / Effort / Deps: chore / M / S-139.1 (on
this tree), steward:S-164.3 (on this tree: the conversion output is the provisional base `b04c01cc82`), steward:S-164.9
(done), steward:S-164.10 (not on this tree). Flag: none (a chore).

### Readings this Story makes

1. **Order.** Story 139.7 was to be built first; it stopped before any code (its plan, Readings item 1). Nothing here
   depends on it: the two Stories share no file.
2. **Facts that differ from the Given (read at build, `b04c01cc82`).** The conversion has moved the eight files into
   the initiative folders and rewritten every store path its map resolves (`scripts/bmad_v7_convert.py`,
   `rewrite_paths`): marshal's file names `planning-artifacts` 45 times, not 138, and `program-pyforge` 93 times. What
   it left are globs with a wildcard in the station's place (`_bmad-output/projects/*/planning-artifacts/...`), which
   its map cannot resolve, and globs it re-pointed to an initiative sub-folder that holds no file (`prds/**`,
   `architecture/**`, `briefs/**`). `_bmad-output/policy-defaults.toml` was not moved: the judgments companion lists it
   `left_in_place`, owner marshal Story 139.14. The skill-path counts hold: 15 non-comment lines in marshal's file, 99
   in the eight, and `docs/governance/spec-feature-flag-governance/**` at marshal's line 965.
3. **A slug that names no station.** `initiative_dir` raises for a name that is no station. Only the eight stations
   have an initiative, and only their files moved; a project slug that names no station (the unit tests' `acme`)
   keeps its pre-move place. Measured: making every slug go through `initiative_dir` turned 574 unit tests red, 504 of
   them on `acme`. One helper in `cli/config.py`, `project_policy_dir`, answers both, and the policy path and the
   gate's fence read it. *For the lead:* if a non-station slug should refuse instead, those tests move to a station.
4. **The policy template.** No marshal module renders a station policy from a template. The Story's words are read as
   the repo-defaults file, `_bmad-output/policy-defaults.toml`, which names no store path, so it does not change, and
   the generated `worktree_seed_paths` base path in `core/policy.py`, which names the Tier-3 folder, which stays (ruling
   (ae)).
5. **The default epic surface.** `planning-artifacts/specs/**` granted a build its story specs and none of the
   station's governance files. Its v7 counterpart is the build's plan: `<initiative>/tickets/**/*-plan.md`. The
   `tickets.toml` files, story files, Specs and the policy itself stay outside, as governance files stayed outside.
   `implementation-artifacts/**` is answered by `execution_dir`.
6. **The eight files' content (stop and report).** The Story's changes to them (re-point the unresolved globs; marshal's
   fifteen `.claude/skills/` lines to `.agents/skills/`) cannot be a hand edit (the launch brief) and cannot be a step
   of the conversion here (its rewriting steps are steward Story 164.4's). They are handed to the lead as a patch with
   each file and line. The glob test lists every glob that does not match yet with its reason, so it is green on this
   tree except for marshal's own skill-path lines, which the Story does not let it list.
7. **The flag-governance Spec** (`docs/governance/spec-feature-flag-governance/**`, marshal's line 965) moves into the
   guild initiative with Story 164.10, not on this tree; the line waits. Command to run once it lands: the glob test,
   below.
8. **`adapters/vcs_git.py` does not change.** Its `_is_planning_artifact_path` fences what a landing's bookkeeping
   publish may write under the preflight opt-out, `_bmad-output/projects/<slug>/planning-artifacts/`. The Story's
   When does not name it, and a landing still writes there until Story 139.6 moves its writes to the plan: fencing it
   to the initiative folders here turned three real-git landing tests red
   (`test_dispatch_land_finalize.py::test_against_real_git_*`) and six publish tests of `test_vcs_git.py` (measured on
   the lane, then reverted). It is a `deferred:` entry for Story 139.6.
9. **The tests this Story repairs.** Six live-tree modules read marshal's or every station's tracked policy, or the
   upstream register, at the pre-move place, and were red on `b04c01cc82`; they now read it through `initiative_dir`
   or through the code (`test_policy_live_tree.py`, `test_model_cost_live_tree.py`, `test_spin_live_tree.py`,
   `test_upstream_cli_live_tree.py`, and through `conventional_project_policy_path`, `test_tier_routing.py` and
   `test_factory_challenge_live_tree.py`). `test_harness_policy_render_live_tree.py` held the pre-move path and is
   restated to the initiative folder; `test_upstream_cli.py`'s fake register path likewise. Each restated test is red
   on the pre-change source (log in the build's scratch: 8 failed).

### Living CAP citations

- spec-pyforge-marshal, Constraint "The station policy lives with its initiative" (2026-12-06).
- spec-pyforge-marshal:MARSHL-CAP-6 (amended 2026-12-07); MARSHL-CAP-7, MARSHL-CAP-189 and MARSHL-CAP-190 (realized, no text change).

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Every store path comes from `pyforge.core.planning_store`; no marshal module spells a store literal.

**Never:**
- Never hand-edit a file under `_bmad-output/` other than this plan; never edit the conversion script.
- Never render or write a bmad-loop policy (Story 139.7's).
- Never create a Tier-3 folder from `marshal config` or the gate.

## Acceptance Criteria

**Given** the eight files sit in their initiative folders and marshal looks for them at the v6 place
**When** the project layer, the gate's fence, the default surface and the upstream register answer through
`initiative_dir` (and `execution_dir`)
**Then** `marshal config --project pyforge-<station>` reads the project layer for all eight; a policy that resolves
outside the station's initiative folder refuses with `MRS-POLICY-004`; the glob test holds every glob of the eight files
or lists it with its reason and reds a glob under `.claude/skills/` or `.devin/skills/` naming file and line, the
other stations' skill-path lines listed with their owning Story; the four layers and their order are unchanged
**And** on a fixture checkout with no Tier-3 folder `marshal config` and the gate answer as with one and create none;
both suites and `lint-types` exit 0, the glob test's marshal lines excepted until the patch lands

**Commands (each verdict read from its exit code):** `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` (its two
pytest calls run apart), `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`,
`pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`,
`pixi run --frozen -e pyforge-guild lint-types`.

</intent-contract>

## Binding

- Capability: the Spec's Constraint of 2026-12-06 on the policy's home; MARSHL-CAP-6, MARSHL-CAP-7, MARSHL-CAP-189, MARSHL-CAP-190; FR-49; AD-10,
  AD-16 and AD-27 as written; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entry "Marshal runs on the ticket tree" (2026-12-06);
  `docs/dreams/pyforge-steward.md`, rulings (ae), (ah), (ai), (bd), and for the build (cb), (ce).
- Epic: Epic 139 of `spec-pyforge-marshal`, wave 2; lane branch `v7-w2-marshal-c`, cut from `b04c01cc82`.
- Bar: operator ruling 2026-12-06 (p).
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-marshal-c`, commits `604b4c7073` (tests), `50ce8bda91` (project layer and gate fence), `6e6b435d46`
(default epic surface), `f6b6575870` (upstream register). Left at `in-progress`: the content of the eight policy files
is not changed by this build (reading 6, handed to the lead as a patch), and the flag-governance line waits on Story
164.10 (reading 7).

- New tests red first on `673a884fdb`: 48 failed, 17 passed. On the final commit all pass except
  `test_policy_globs_follow_the_store.py::test_every_glob_of_a_station_policy_follows_the_store[marshal]`, red by
  design until this Story's policy-content part is built: the eight files' globs are re-pointed on the real converted
  tree after the conversion's rewriter fix, Story 164.4's fold and Story 164.10 land (lead session's answer,
  2026-12-12), from the handed patch and the reviewed glob list. The case names marshal's fifteen `.claude/skills/`
  lines; with the patch it is green (checked on a copy: no violation, no stale entry). The patch carries the test's
  companion `NOT_YET_MATCHING` entry for `.agents/skills/bmad-build-auto/compile-epic-context.md`: it is true only
  once the patch re-points that line, since `stale_entries` reds a listed glob the file does not hold.
- Restated tests, each red on the pre-change source (8 failed): `test_upstream_cli.py` (its fake register path),
  `test_upstream_cli_live_tree.py`, `test_harness_policy_render_live_tree.py::test_conventional_project_policy_path_lands_on_the_repo_root`.
- Failing ids against `b04c01cc82`: package unit half 8 to 7, package second half 0 to 0, live half 117 to 99. One
  new id, the `[marshal]` case above. Nineteen live ids repaired (reading 9). The unit id
  `test_harness_bmadloop_preflight.py::test_harness_version_matches_the_real_installed_package` passes now and was
  red on the start run; no change of this build touches it.
- `tests/scripts/test_planning_store_has_one_resolver.py`: 15 passed, exit 0. `lint-types`: exit 0.

2026-12-12 (the lead session's bookkeeping, no change of status): the separate review of the lane `v7-w2-marshal-c` (head `88f88bda01`) passed this Story's code part with no send-back, and the policy-content part is not built and not reviewed and waits for the lead session's integration after the fold; the review added three deferrals to this plan (two for Story 139.2, one low), corrected the locations of two others, and found that "package unit half 8 to 7" above is an environment artifact, since `test_harness_bmadloop_preflight.py::test_harness_version_matches_the_real_installed_package` needs the environment's `bin` on `PATH`.

### Reviews and `done`, 2026-12-12 (the lead session)

Three review rounds and one send-back. (1) The code part, on lane `v7-w2-marshal-c` (head `88f88bda01`), passed with ten
deferrals and no send-back; the policy-content part was not built then, so the Story stayed `in-progress`. (2) The lead session's
integration of that content on the folded tree (lane `v7-w2-integ-b`, `f4cb6e4ff6..6ff8669639`) was reviewed by `a77fd88654fc875c8`
and SENT BACK once: the re-targeted memlog glob, on 177 lines of the eight policies, matched 31 memlogs (the 9 initiative memlogs
and 22 PRD, architecture and brief ones) where the old globs meant the 14 Spec memlogs, so a write boundary was loosened (the
gate's `fnmatch` lets `*` span `/`). (3) The fix (lane `v7-w2-integ-c`, `f19a8fb109..44f1af0bf9`, builder `a2b379b6773f7ac39`) was
re-reviewed by the same reviewer and passed with two low deferrals. So `review_loop_iteration` is 3.

Measures, as the reviewers took them. Round 1: unit and meta half 14,150 passed and 7 failed (all `test_dispatch_cfe_commit`);
second half 32 passed; live half 485 passed, 68 failed and 31 errors (99 ids), the builder's lists; against the base 19 live ids
were repaired and 1 is new (the `[marshal]` glob case, red by design); about 30 mutants were all red. Round 3: no wide memlog
line is left; the 177 sites hold the eight explicit paths; 0 of 1,426 memlog-named globs match a companion; a planted write to a
companion memlog is refused (`MRS-GATE-007`) in all eight policies, and six of them accepted it before the fix; the new test is
red on `2cf370618b` and the glob test 33 green; the epic 96 line matches 2,249 canonical plans (53 minted since v6; the
11 story files of not-started Stories are not covered); the architecture lines match their old per-folder counts (24; marshal's 3);
the guild lines name 3 files; the retired untracked line is dropped; of 5 mutants 4 were killed. The live half is 11 failed,
570 passed and 31 errors, the builder's end ids, with none new and 6 repaired; the core ratchet is 18; the steward ratchet 7, the
same. The review notes duplicate lines in mason's epic 19 array and steward's epic 136 array, which were there before (information).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The policy content is the integration's, built on the folded tree: marshal's 15 `.claude/skills/` lines read `.agents/skills/`;
   the 42 store globs the conversion left unresolved are re-pointed or listed with a reason; the glob test's 41 cleared entries are
   removed; `project-context.md` stays with a reason.
2. The fix names each station's own initiative memlog path (the eight explicit paths, not an `[a-z]` glob); the lead session accepts
   the widening of the narrowed guild lines to the atlas and steward fold lines, since they name the same three files and narrower
   is the rule's intent.
3. `marshal adapters smoke` stays unparked (the first review's D5), for the operator's wave report; the text mode of
   `marshal homes` and `marshal status` that prints no "parked" went to Story 139.18.
4. Five of the plan's entries are removed as closed, each read at this close: the two readers of the pre-move policy path
   (`marshal adapters` now reads through `dispatch_policy_path`, and no `PROJECT_POLICY_RELPATH` use is left in `cli/adapters.py` or
   `cli/seed.py`); the policy-content part (the integration, above); the landing's fence (`_is_planning_artifact_path` returns
   `_is_initiative_path`, Story 139.6); `compose_dispatch_policy` (Story 139.2: `dispatch_policy_path`); and the 28 live tests of
   the pre-move place (Story 139.2: they build the path through `initiative_dir`). The doctor id the first review named
   (`test_marshal_ast_scan_covers_expected_segments`) is Story 83.8's, now landed.
5. Left for the lead session: the sentences the builder's note gives, which no kept file states word for word (the `surface:` lines
   naming the policy and `upstream-register.json` at their old paths, and the wording of MARSHL-CAP-189, which still says "its
   planning/implementation-artifact trees"); the eight `surface:` globs of `initiative-pyforge-marshal.md` line 11 still name
   `_bmad-output/projects/pyforge-<station>/planning-artifacts/marshal-policy.toml`.

Landed on the wave's branch by cherry-pick: the code part, lane `v7-w2-marshal-c`, `d290f3f74a` (the tests) to `9c730548db` (the
upstream register); the integration, `91193e0b85` (the eight policies and the glob test) and, after the send-back, `4c08f02194`,
`2d5cce02fa` and `854c24567e`.

Stays open: four deferral entries (all low); the lead session's sentences of decision 5. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-c` from the Story's text in `epics.md`, released by ruling (cb), built
  in one session with Story 139.7 under ruling (ce). Status `draft`.
- 2026-12-12: readings and commands filled in; `ready-for-dev`, then `in-progress` as the tests were written red
  (`test_policy_home.py`, `test_policy_home_live_tree.py`, `test_policy_globs_follow_the_store.py`: 48 failed, 17
  passed on `673a884fdb`).
- 2026-12-12: built; Result filled in. Stays `in-progress` until the policy content lands and Story 164.10
  gives the guild initiative its flag-governance Spec.
- 2026-12-12: `done`, closed by the lead session after three review rounds (a pass of the code part, a send-back of the
  integration, and the narrow re-review of its fix, which passed; `review_loop_iteration` is 3). Five entries are removed as
  closed, two are added, and the Result's last part holds the reviews, the lead session's decisions and what stays open.

## Criteria from v6 epics.md (Story 139.8)

As an operator whose gates and tiers are declared per station,
I want marshal to find a station's policy in its initiative folder and every path the policy names to follow the store,
So that policy composition, the gate's fence and the per-epic surfaces read true after the conversion.

**Type:** chore • **Effort:** M • **Deps:** S-139.1, steward:S-164.3 (the conversion moves the eight files), steward:S-164.9 (moves the skills; a glob under `.agents/skills/` matches an estate skill only after it), steward:S-164.10 (moves the flag-governance Spec into the guild initiative) • **FR/AD:** the Spec's Constraint of 2026-12-06 on the policy's home; spec-pyforge-marshal:MARSHL-CAP-6 (amended 2026-12-07, its sentence on matchers in marshal's policy); spec-pyforge-marshal:MARSHL-CAP-7, MARSHL-CAP-189 and MARSHL-CAP-190 (realized, no text change); FR-49 follows; AD-10, AD-16 and AD-27 as written; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_harness_policy_render.py`, `_bmad-output/policy-defaults.toml`, `_bmad-output/projects/pyforge-atlas/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-doctor/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-herald/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-marshal/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-mason/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-scribe/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-steward/planning-artifacts/marshal-policy.toml`, `_bmad-output/projects/pyforge-warden/planning-artifacts/marshal-policy.toml` (in the eight policy files this Story changes only the lines that name the store or an initiative, and in marshal's own also its skill-path lines), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/upstream.py`
**Given** the project layer is found at `_bmad-output/projects/{slug}/planning-artifacts/marshal-policy.toml` (`cli/config.py:477`); the gate fences a policy path to its project folder and derives a default surface from `planning-artifacts/specs/**` and `implementation-artifacts/**` (`cli/gate.py`, `core/gate.py:395-396`); marshal's own policy file names `planning-artifacts` 138 times; in the rehearsal's converted initiative the file sits in the initiative folder; marshal's own file names a path under `.claude/skills/` on fifteen lines that are not comments and `docs/governance/spec-feature-flag-governance/**` on one (`:965`); and the eight files together name `.claude/skills` on 99 lines, each of which matches nothing once the skills are links, since git matches no path below a link (the one-tree rehearsal of 2026-12-07)
**When** the project layer is `marshal-policy.toml` under `pyforge.core.planning_store.initiative_dir`; the fence is the initiative folder; the derived default surface and the policy template name the ticket tree's paths; each of the eight files' own globs are re-pointed where the conversion's path rewrite left one unresolved; marshal's own file names `.agents/skills/` wherever it named `.claude/skills/` (operator ruling 2026-12-07 (bd): 'One real tree for everything') and names the flag-governance Spec at its place in the guild initiative (operator rulings 2026-12-07 (ah): 'Move into the store now' and (ai): 'A ninth initiative (Recommended)'); and in the other seven files this Story changes only the lines that name a path of the store or an initiative, a governance Spec's place in the guild initiative among them: a line that names a skill path is `steward:S-164.11`'s in the files of steward, mason, atlas and warden, `doctor:S-83.14`'s in doctor's, `herald:S-74.5`'s in herald's and `scribe:S-44.11`'s in scribe's, and the fifteen such lines of marshal's own file are this Story's, not Story 139.21's; and, placed 2026-12-10 with its file, `marshal upstream` reads `upstream-register.json` through `pyforge.core.planning_store.initiative_dir`, at the place the conversion leaves it in marshal's initiative folder, where `cli/upstream.py:38-44` holds the path `_bmad-output/projects/pyforge-marshal/planning-artifacts/upstream-register.json`
**Then** `marshal config --project <station>` prints each key with its winning layer for all eight stations, as before the move; a policy path that resolves outside the station's initiative folder refuses with the gate's existing code; a test holds that every path glob in the eight files matches at least one tracked file or is listed with its reason, and reds a glob under a harness folder of links (`.claude/skills/`, `.devin/skills/`) whatever it matches, naming the file and the line, with one listed exception that only shrinks: a skill-path line of another station's file, listed with the Story that owns it (`steward:S-164.11`, `doctor:S-83.14`, `herald:S-74.5` or `scribe:S-44.11`) until that Story lands; the four layers and their order are unchanged (`test_policy.py`)
**And** the rendered bmad-loop policy is not part of this Story (the loop homes are parked, Story 139.7); on a fixture checkout whose Tier-3 folders do not exist `marshal config` and the gate answer as they do where the folders exist, and create none (operator ruling 2026-12-07 (ae): 'Stays, add fresh-machine Story (Recommended)'; steward's Story 165.12, the fresh machine, waits on this Story); both marshal suites and `lint-types` exit 0
**Status:** backlog (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-78` (FR-49). Restored: `MARSHL-REQ-78` from `archive-v6/epics.md` line 12916 (Story 139.8's `**FR/AD:**` line: `FR-49`).
