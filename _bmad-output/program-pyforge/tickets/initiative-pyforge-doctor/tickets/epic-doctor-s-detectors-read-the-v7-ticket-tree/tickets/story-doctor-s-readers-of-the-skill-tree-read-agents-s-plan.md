---
title: "83.14: Doctor's readers of the skill tree read `.agents/skills/`"
type: chore
ticket: 14
created: '2026-12-16'
status: done
story: 83-14-doctor-s-readers-of-the-skill-tree-read-agents-skills
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/skill_tree.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/general_docs_consistency.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py", "scripts/docs_skills_catalog.py", "tests/scripts/test_docs_skills_catalog.py", "src/shared/packages/pyforge-doctor/tests/unit/", "src/shared/packages/pyforge-doctor/tests/meta/test_no_reader_reaches_a_skill_through_a_harness_folder.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/marshal-policy.toml", "docs/map.yaml", "pixi.toml", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/checks/env_hygiene.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/prescribe.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "docs/_STYLE_GUIDE.md", "docs/how-to/", "docs/tutorials/", "docs/explanation/"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - scripts/governance_currency_check.py
  - scripts/v6_planning_path_check.py
warnings:
  - >-
    Built on doctor's lane `v7-w2-doctor-i`, cut from the wave tip `9c5ec7258a`, after Story 83.13 in the same lane.
    Doctor's lane `v7-w2-doctor-h` builds Stories 83.8 and 83.11 at the same time: both touch
    `sources/factory.py`, 83.8 also `tests/meta/test_bmad_drift_tier3_marshal_shapes.py`, `docs/map.yaml` and the contract.
    This Story changes two lines of `factory.py` and one entry of `docs/map.yaml`.
  - >-
    The generated pages this Story makes stale (`docs/reference/skills-catalog.md`, `docs/how-to/pixi-tasks.md`, and the
    stamp of the catalog's entry in `docs/map.yaml`) are not regenerated here: the lead regenerates every page once at the
    wave close. The catalog page was already stale on the start commit (`docs-skills-catalog --check` exits 1).
deferred:
  - summary: >-
      Eleven `sources:` entries of seven pages read a skill file under `.agents/skills/` that changed after the page's
      `verified:` date: each page's owner re-reads it against the file and re-stamps it. Before this Story each such
      entry read "not found in git history", because git matches no path below a link.
    evidence: >-
      `docs/tutorials/getting-started.md` (`health_check.py`, touched 2026-12-16, verified 2026-12-12),
      `docs/how-to/monitor-the-fleet.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`,
      `docs/explanation/enterprise-deployment.md` (four entries) and `docs/explanation/mcp-server-architecture.md` (four
      entries), read with `pyforge.doctor.sources.docs_currency.gather` on the last commit; the list is
      `t83-14/skill-sources-after.txt` in the lane's scratch folder. `docs-currency-check` exits 2 before and after. The
      separate review read the same: `docs/tutorials/getting-started.md` and `docs/how-to/air-gapped-mirror-setup.md` go from
      1 to 2 stale sources, and `docs/how-to/run-and-understand-detectors.md` is newly stale (its sources `pixi.toml`,
      `health_check.py`, `enterprise-deployment.md`, `.scripts/build_steps.sh` and `docs_currency.py`); the lead session
      re-verifies them at the wave close.
    location: docs/tutorials/getting-started.md:1
    severity: low
  - summary: >-
      Doctor's identifier check (`_resolves_as_identifier`) mirrors `scripts/governance_currency_check.py` and resolves a
      skill under `.agents/skills/` (this Story, closing the deferral of marshal Story 139.19's review), but not the rule
      the script also holds: a name `skills-lock.json` lists resolves even when its folder is absent.
    evidence: >-
      `scripts/governance_currency_check.py` `_resolves_as_identifier` reads `_locked_skills(ROOT / SKILLS_LOCK)`;
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py` does not. Every locked skill has its
      folder on this tree, so no finding differs today.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py:505
    severity: low
  - summary: >-
      Four test modules of Doctor's still read or name a skill through `.claude/skills/`, each in another Story's Surface:
      the persona and skill tests are Story 83.12's, the Tier-3 shapes test is Story 83.8's, the root locator of the
      portal test names the harness folder to find the checkout.
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py` (line 31, and twelve more),
      `src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py` (line 19, and eight more),
      `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` (line 38) and
      `src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py` (line 25); each is a baseline entry of the
      repository guard of Story 165.4, which Story 83.12 and Story 83.8 prune. Read at the close, 2026-12-12: Story 83.8
      landed and left the Tier-3 shapes test with no such line, so three modules remain (13, 9 and 2 lines).
    location: src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py:31
    severity: low
  - summary: >-
      The skills catalog page says 133 skills and the generator lists 120, so `docs-skills-catalog --check` exits 1
    evidence: >-
      2026-12-12, the separate review of Story 83.14. The page's line 18 reads "133 skills ... as of this render" (rendered
      2026-12-06); the catalog lists 120 before and after this Story, and `--check` exits 1 before and after. The lead
      session regenerates the page, `docs/how-to/pixi-tasks.md` and the catalog's stamp in `docs/map.yaml` once, at the
      wave close.
    location: docs/reference/skills-catalog.md:18
    severity: low
---

<intent-contract>

## Intent

**Problem:** since steward Story 164.9 `.claude/skills/` holds one relative link for each skill and the skill is a real
folder under `.agents/skills/`. Git matches no path below a link, and `rglob`, `os.walk` and `**` do not enter one.
Doctor's readers still name `.claude/skills`: the docs-currency check dates a page's cited skill file with `git log`
(a path below a link has no history, so every such page reads stale), the stray-file check and the identifier check walk
the harness folder, the capability-effect caller scan walks `.claude/skills` for Python (it finds nothing below the links),
the skill-brief check and the Factory source read through it, and the catalog generator lists what git keeps under it.

**Approach:** one constant names the real root; each reader takes it from there; a cited source given under a link is
resolved to its real path before git is asked for its date; the catalog lists the directories git keeps under the real tree.

### Readings this Story makes

- **The constant.** `pyforge/doctor/skill_tree.py` holds `SKILLS_ROOT` (`.agents/skills`, repo-relative) for the package's
  readers; `scripts/docs_skills_catalog.py` keeps a constant of its own (a script, run where the package may not be
  installed), as it keeps `PAGE_REL` and `GENERATOR_REL`. `sources/bmad_method.py` already read `.agents/skills`
  (Story 83.9); it takes the constant instead of a second spelling.
- **Dating through a link.** `last_touch` resolves each cited path to its real path (the repository-relative path after
  following every link) before it runs `git log`; a path with no link is unchanged.
- **Docstring-only lines** (`checks/env_hygiene.py`, `prescribe.py`, `sources/deps.py`, `sources/chain.py`): comments and
  docstrings that name `.claude/skills/...` as a place are brought to the real path; none of them is read.
- **`docs_currency.py:493`** (the deferral of marshal Story 139.19's review): it is this Story's, the `skill_dir` of
  `_resolves_as_identifier`. It mirrors `scripts/governance_currency_check.py`, which since 139.19 resolves a skill under
  `.agents/skills/` and also counts a name `skills-lock.json` lists; this Story moves the root and leaves the lock rule, a
  `deferred:` entry below.
- **The meta-test** judges string constants and path joins of the package's source, of the scripts doctor's initiative
  surface names and of the generators `scripts/docs_*.py` (Doctor's Story 30.3 built them); it loads the repository guard
  of steward Story 165.4 (`scripts/v6_planning_path_check.py`) for its reading of a skill path under a harness folder,
  and has no baseline of its own. `scripts/bmad_drift_check.py` is outside it (its skill root is steward 165.11's).
- **Not this Story's:** the persona and the skill doctor's own tests read (Story 83.12), `tests/meta/test_bmad_drift_tier3_marshal_shapes.py`
  (83.8's lane), the workflow filters, surface globs and allowlist lines (steward 164.11), the layout check (164.9).

## Boundaries & Constraints

**Always:** show each new or restated test red first; read every verdict from its exit code; keep every check code and
every finding's shape (only a path inside it moves to the real tree); count the catalog's skills before and after.

**Never:** regenerate a generated page; edit a `SPEC.md`, a memlog, a ledger, a Dream, the capability id map or an
initiative ticket; stamp the spec-surface baseline; add a second resolver for the store.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.14 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-84, DOCTOR-CAP-17, DOCTOR-CAP-11 and DOCTOR-CAP-62 realized with no text
  change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the Story's unit tests and the meta-test; the four checks (`docs-skills-catalog --check`, `docs-currency-check`,
`capability-effect-check`, `general-docs-consistency-check`) on the start commit and the last; doctor's two halves,
`tests/scripts` in `pyforge-ci`, the docs generators and the two cross-station ratchets compared by failing test id with
the start commit (`9c5ec7258a`); `lint-types`; the planning-store guard; the repository guard of Story 165.4.

## Result

**Built** (commits on `v7-w2-doctor-i`; the plan's own commits are `1da701dc77` and `6319641f4b`):

- `7ad7ead092`: `pyforge/doctor/skill_tree.py` (new; `SKILLS_ROOT`, `SKILLS_ROOT_REL`); `docs_currency.py` (`:505`, the identifier
  check that marshal 139.19's review deferred, the stray-file check, and `last_touch`, which follows each link to the real
  path before `git log`), `capability_effect.py` (the Python corpus walks `.agents/skills`; a surface fragment under it is a
  document), `general_docs_consistency.py`, `factory.py` (`_skill` and a cited writer), `bmad_method.py` (its constant is
  `SKILLS_ROOT`), the comments of `checks/env_hygiene.py`, `prescribe.py`, `sources/deps.py` and `sources/chain.py`; their tests;
  and `tests/meta/test_no_reader_reaches_a_skill_through_a_harness_folder.py` (new).
- `a6d814fa52`: `scripts/docs_skills_catalog.py` lists the directories git keeps under `.agents/skills` (its own constant),
  its test restated, and the `docs-skills-catalog` task's description in `pixi.toml`.
- `e63b10d454`: doctor's `marshal-policy.toml` (the 14 lines name `.agents/skills/`), the contract's rows for
  `general-docs-consistency` and `docs-currency`, the `sources:` entry of `reference/skills-catalog.md` in `docs/map.yaml`, and
  the 13 `sources:` entries of the seven pages on doctor's surface that named a skill path (`verified:` untouched).
- `bbe37836bf`: the five v6-guard entries this cleared are pruned (`docs/how-to/troubleshooting-recipe-builds.md`,
  `scripts/docs_skills_catalog.py`, `docs_currency.py`, `general_docs_consistency.py`, `test_live_checks_env_hygiene.py`).
- `d8cbb18743`, `11200b5220`: the meta-test and two tests spell no skill path whole (the repository guard reads a string
  constant whole, and steward's scan reads a literal path of a tracked file as a read outside the package), and the meta-test takes
  the retired-path guard's own `_live_files()`, so it hands the root to nothing.

**Each Then, with its test and red log** (red on the start commit's sources: `lane-doctor-i/t83-14/red-doctor.log`, 16 failed and
224 passed; `red-catalog.log`, 11 failed and 3 passed; the passes are controls, such as a cited path with no link):

- The catalog lists the skill once: `test_a_skill_with_a_harness_link_is_listed_once`,
  `test_in_a_git_tree_the_real_skill_is_listed_once_with_its_link_tracked_beside_it` and the restated `discover_skills` tests
  (their trees hold the real folder only; each failed on the old generator), in `tests/scripts/test_docs_skills_catalog.py`.
- `docs-currency` reds a page whose cited skill file changed after `verified:`, and passes it once re-stamped:
  `test_a_cited_skill_file_given_under_a_harness_link_is_dated_by_its_real_path` (three `verified:` dates, over a git tree with the
  real skill and the link; the old code read "not found in git history" for all three), in `test_sources_docs_currency.py`.
- The stray-file check names a file planted in the real skill folder: `test_skill_dir_stray_readme_emits_warn` (with the link) and
  `test_the_stray_file_check_needs_no_harness_link`; `test_a_skill_only_the_real_tree_holds_resolves_as_an_identifier` and its
  counterpart for the identifier check.
- `capability-effect` finds the caller in a skill file: `test_the_corpus_reads_a_skill_script_through_the_real_tree_once` (the old
  walk of `.claude/skills` found nothing below a link: red with the link in place), `test_a_caller_in_a_skill_script_counts_without_git_and_without_a_link`
  and `test_a_surface_fragment_naming_a_skill_file_is_a_document_surface`, in `test_sources_capability_effect_caller_reach.py`.
- The skill-brief check finds a package's brief: `test_pre_story_22_1_doctor_readme_fires_against_skill_brief` (evidence names the
  real path), `test_the_skill_brief_check_finds_a_brief_with_no_harness_link`, `test_a_brief_only_the_harness_folder_holds_is_no_brief`;
  the Factory source: `test_a_skill_the_factory_could_not_read_is_named_by_its_real_path`.
- The meta-test: `test_no_reader_of_doctors_reaches_a_skill_through_a_harness_folder` named exactly the lines the Story's Given
  names (`docs_currency.py` 493, 775 and 784, `capability_effect.py` 322 and 413, `general_docs_consistency.py` 115, `factory.py` 251
  and 460, `docs_skills_catalog.py` 134, 159 and 165) before the change and none after; six planted spellings fail naming file and
  line, five that must pass do (the real root, a docstring, a comment, `.claude/tools`).
  Where a Then reads "with the link in place", the old code reads a file through a link well enough: those tests fail on the path
  they report (`.claude/skills/...` against `.agents/skills/...`) or, where the harness folder is the only difference, on the
  tree without a link.

**Evidence the Story's And asks for**

- Catalog skill count before and after: 120 and 120, the same 120 names (`catalog-before.txt` against the new listing). The page's
  own text says 133, rendered 2026-12-06, so it was stale before this Story; `docs-skills-catalog --check` exits 1 before and after.
- `capability-effect-check` 0 and 0; `general-docs-consistency-check` 0 and 0; `docs-currency-check` 2 and 2, its 64 lines the same but
  one (`docs/tutorials/getting-started.md`: 1 stale source became 2, a skill file now dated by its real path).
- `scripts/bmad_drift_check.py` holds no harness skill path on this tree (steward moved it), so the meta-test reads it with the rest.

**The bar** (start: `lane-doctor-i/start` on `9c5ec7258a`, the same tree as this Story's start but for plans; final:
`final-83-14b` on `d8cbb18743`; `11200b5220` after it changes one call in the meta-test, re-run: that test 13 passed, steward's
trigger-map test 7 failed as at the start with none naming a file of this Story, `lint-types` exit 0): doctor unit and meta 0 and 0
failing (3111 and 3144 passed); doctor live 101 and 101, new 0, repaired 0 (1476 and 1491 passed; the 15 new are the meta-test's 13 and the
two station-exclusion scans of the new module `skill_tree.py`); the speed-budget test failed at the start and at the end under a machine load of 50 and passed in quieter
runs; `tests/scripts` in `pyforge-ci` 3 and 3; `scripts-lib-test` 13 and 13; the docs generators 0 and 0 (88 and 91 passed); the
aggregate scripts 0 and 0; core's ratchet 0 and 0; steward's trigger-map test 7 and 7; the planning-store guard 0 and 0;
`lint-types` exit 0; `pixi lock --check` exit 0; `ad_citation_check.py` and `v6_planning_path_check.py` exit 0.

**Files outside the Surface the Story lists, and why:** `checks/env_hygiene.py`, `prescribe.py`, `sources/deps.py`, `sources/chain.py`
(comments and a docstring that name the path, the Story's And); `sources/bmad_method.py` (one line: its constant is `SKILLS_ROOT`);
`tests/unit/test_live_checks_env_hygiene.py` (its skill scripts folder); `contract.md` (two rows); the seven pages (`sources:` lines);
`scripts/v6_planning_path_baseline.toml` (five entries pruned). Shared with lane `v7-w2-doctor-h`: `sources/factory.py` (two lines),
`docs/map.yaml` (one entry), the contract (two rows; the `bmad-drift` row is left to them, see below). No function of
`sources/store.py` or another shared function changes.

**Decisions for the lead**

1. The generated pages are not regenerated (the lead does it at the wave close): `docs/reference/skills-catalog.md` (intro text and
   its 133 skills against 120 now), `docs/how-to/pixi-tasks.md` (the task's description), and the stamp of the catalog's entry in
   `docs/map.yaml`. Recommendation: regenerate them once, with the catalog's generator and the pixi-tasks generator.
2. `pixi.toml` changes one task description only; `pixi lock --check` exits 0. `environment.yaml` is not regenerated, because
   nothing it derives from moved. Recommendation: no change.

**Texts for the lead**

- Contract row `bmad-drift` (line 447 of `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, a row Story 83.8
  rewrites, so not edited here): the Factory source now reads `.agents/skills/`. Current: "...; `.claude/skills/`; `docs/dreams/`..."
  Proposed: the same row with `.agents/skills/` in place of `.claude/skills/`.
- No `SPEC.md` sentence changes: DOCTOR-CAP-84, DOCTOR-CAP-17, DOCTOR-CAP-11 and DOCTOR-CAP-62 are realized with no text change.
- Surface reconcile line for `spec-pyforge-doctor`, the paths that moved: the files under `src/shared/packages/pyforge-doctor/` named
  above, `scripts/docs_skills_catalog.py`, `tests/scripts/test_docs_skills_catalog.py`, `pixi.toml`, `docs/map.yaml`, `docs/_STYLE_GUIDE.md`,
  `docs/how-to/monitor-the-fleet.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/troubleshooting-recipe-builds.md`,
  `docs/tutorials/getting-started.md`, `docs/explanation/enterprise-deployment.md`, `docs/explanation/mcp-server-architecture.md`.
- Root handoffs for steward's `ROOT_HANDOFF_INPUTS`: none (the meta-test is `live_tree` and reads `scripts/v6_planning_path_check.py` and
  the files the retired-path guard's `_live_files()` names, as that guard does).

**Not verified:** a depth-2 clone run (no test of this Story reads this repository's git history; the dating tests build their own
repositories); the review is a separate session's.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build, for this Story and Story 83.13 together (reviewer `a8cf20cd3387cb665`, lane
`v7-w2-doctor-i`, `9c5ec7258a..d1ddce213f`). It passed this Story with three low deferrals and no send-back, so
`review_loop_iteration` is 1.

Measures, as the reviewer took them. The readers read `.agents/skills/`; the planted constants are named by the meta-test with file
and line; `_real_rel` leaves a path that is no link alone; the catalog lists 120 skills before and after. The new tests are red on
the start sources (26 of 241). Suites on `d1ddce213f`: doctor package and meta 3,144 passed; the live half's 13 failures and 88
errors are the start's set, with none new; the catalog test 14 passed; the core ratchet 18; the steward ratchet 7 = 7, with no new
root handoff. `docs-currency-check` exits 2 at the start and at the head alike.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The generated pages the Story leaves (`docs/reference/skills-catalog.md`, `docs/how-to/pixi-tasks.md` and the catalog's stamp in
   `docs/map.yaml`) are regenerated once at the wave close; `environment.yaml` is not regenerated, since the Story changes one task
   description in `pixi.toml` and nothing it derives from.
2. The `bmad-drift` row of the contract takes `.agents/skills/` in the close of Story 83.8, whose rewritten row carries this Story's
   path; this close edits no contract row. No capability text changes: DOCTOR-CAP-84, DOCTOR-CAP-17, DOCTOR-CAP-11 and DOCTOR-CAP-62
   are realized as written.
3. Four doctor test modules naming `.claude/skills/` are other Stories': the persona and skill tests are Story 83.12's, the Tier-3
   shapes test was Story 83.8's (clean at this close), and the portal test's root locator keeps the harness folder to find the
   checkout. The plan's third entry says so.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-i`, 9 picks, `b49dd5162b` (the plan, ready for dev) to `3230594a14`
(the plan in review).

Stays open: four deferral entries (all low); the lead session's regeneration of the generated pages and the re-verification of
the stale `sources:` pages at the wave close. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session.
- 2026-12-16: moved to in-progress by the build session.
- 2026-12-16: built and moved to in-review by the build session; `docs_currency.py:493` is this Story's (the deferral of marshal
  Story 139.19's review), and what it leaves to other Stories is under `deferred:`.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1). Two
  entries are corrected from the review and the read at the close, one is added, and the Result's last part holds the review,
  the lead session's decisions and what stays open.

</intent-contract>
