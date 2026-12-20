---
title: '165.1: The upgrade duty moves BMAD by pinned refs: its pre-flight and its apply read v7'
type: chore
ticket: 1
created: '2026-12-12'
status: done
story: 165-1-the-upgrade-duty-moves-bmad-by-pinned-refs-its-pre-flight-and-its-apply-read-v7
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_reconcile.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_pin_fan_out.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_next_rehearsal.py", "src/shared/packages/pyforge-steward/tests/unit/upgrade_testkit.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py", "src/shared/packages/pyforge-steward/tests/meta/test_release_cadence_runbook.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/data/__init__.py", ".agents/skills/pyforge-steward/0.1.7/pyforge-steward/", ".agents/skills/pyforge-steward/skill-brief.yaml", "docs/reference/station-cheat-sheet.md", "docs/map.yaml", "docs/how-to/bootstrap-a-machine-with-steward.md", "docs/how-to/move-vendor-extracts-through-the-corridor.md", "docs/how-to/read-steward-registers.md", "docs/how-to/station-cli-operations.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/failure-modes.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md", "docs/how-to/upgrade-bmad-core.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-the-installed-bmad-skills-come-from-one-module-s-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-v7-setup-runs-from-tracked-answers-the-v6-leftov-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-every-skill-is-a-real-folder-under-agents-skills-plan.md
  - scripts/skill_lock_check.py
  - scripts/bmad_setup.py
  - scripts/bmad_override_check.py
  - docs/governance/bmad-module-set.toml
warnings: []
deferred:
  - summary: >-
      release-cadence.md's numbered steps 2 to 4 still give the 6.x commands (author a release catalog from the
      unpacked package, the installer apply, --no-shims), so CAP-37's runbook does not yet describe a v7 release.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. Owner: steward Story 165.2, whose Surface and Then take the
      runbook's steps 2 to 4 by an amendment (the lead session's decision of 2026-12-12). Read 2026-12-12 at build:
      steps 2 to 4 of the runbook name data/bmad_core_releases/<target>.yaml, the installer and --no-shims, none of
      which the v7 duty has (the steps start at lines 24, 34 and 44). This Story changed only the @next section,
      which NEXT_REHEARSAL_ARGV is held to; rewriting the steps is a runbook change of CAP-37, not the duty's.
    location: >-
      _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md:24
    severity: medium
  - summary: >-
      docs/explanation/enterprise-deployment.md is stale on four conda-forge-expert scripts touched on 2026-12-12
      before this Story, and now on cli.py too; it was not re-verified here.
    evidence: |-
      docs-currency at the lane head names it with 5 stale sources: _http.py, detail_cf_atlas.py,
      vulnerability_scanner.py and cve_manager.py (last touched 2026-12-12 before the lane base) and cli.py
      (this Story). Re-verifying the page means reading it against the four scripts, which this Story did not do.
    location: docs/explanation/enterprise-deployment.md:15 (the frontmatter's `verified:` line; `sources:` at line 2)
    severity: low
  - summary: >-
      The realization register's realize step for BMAD names `--package-root`, which the parser no longer takes (exit
      2), and `{locked}`, the conda version, where `--target` now takes a ref (`docs/governance/realization-register.yaml`
      lines 6 to 8, 16 and 18).
    evidence: |-
      2026-12-12, the separate review of Story 165.1. Owner: steward Story 165.2, whose Surface and Then take it by
      an amendment (the lead session's decision of 2026-12-12).
    location: docs/governance/realization-register.yaml:6
    severity: medium
  - summary: >-
      `estate_realize.py` line 349 runs `steward upgrade bmad-core --target <conda version>`; `--target` now takes
      the module set's ref, so the realize pre-flight must pass `v` and the version read from
      `docs/governance/bmad-module-set.toml`.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. Owner: steward Story 165.2, which passes the module set's own
      ref (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py:349
    severity: medium
  - summary: >-
      The team-memory record on upgrading BMAD core and Skill Forge gives the 6.x command, with `--package-root`
      (line 8); the hub indexes it (`.claude/memory/hubs/skills-tooling.md` line 9).
    evidence: |-
      2026-12-12, the separate review of Story 165.1. Owner: scribe Story 44.9, which rewrites the team-memory
      records that name a v6 path or command.
    location: .claude/memory/feedback/upgrade-bmad-core-and-the-skf-custom-module-only-through-pix.md:8
    severity: medium
  - summary: >-
      `_TAG` and `_COMMIT` in the lock check (`scripts/skill_lock_check.py` lines 87 and 88) end in `$`, so a ref of
      `v7.3.0` followed by a newline passes the pin rule that this Story's apply uses to refuse a branch name; `\Z`
      would not. The script is Story 164.1's.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. No owner Story is named by the review or by the lead session.
    location: scripts/skill_lock_check.py:87
    severity: low
  - summary: >-
      `fingerprint_custom_tree` (`upgrade.py` line 339), with `_walk_files` (line 291), reads a change inside an
      unreadable override folder as no change, so the apply's rule that `_bmad/custom/**` changes only by a named
      rename cannot see it. The lay swap renames aside, so the change stays recoverable.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. No owner Story is named by the review or by the lead session.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:339
    severity: low
  - summary: >-
      `--target-tree` is not checked against `--target REF` (`upgrade.py` line 1160): a checkout at another ref
      reads as the target.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. No owner Story is named by the review or by the lead session.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1160
    severity: low
  - summary: >-
      `--source` is ignored without a word for `--restore` and `--update` (`upgrade.py` line 3103), and a removed 6.x
      flag gets only "unrecognized arguments".
    evidence: |-
      2026-12-12, the separate review of Story 165.1. No owner Story is named by the review or by the lead session.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:3103
    severity: low
  - summary: >-
      The station cheat sheet carries `tree: 4c95084aa9ffb91cfa3d7e9b22dada3b192d9051-dirty` (line 4), the
      generator's dirty-tree mark. The how-to's own sample part of this finding was fixed by `416ee4d85a`.
    evidence: |-
      2026-12-12, the separate review of Story 165.1. No owner Story is named by the review or by the lead session.
    location: docs/reference/station-cheat-sheet.md:4
    severity: low
  - summary: >-
      `test_the_fetch_never_waits_on_a_terminal_prompt` checks only the value of `GIT_TERMINAL_PROMPT`, so a mutant
      that replaces the whole inherited environment of the fetch survives.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.1. Owner: steward Story 165.2, whose build takes it as a
      test-only addition (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py:235
    severity: low
  - summary: >-
      No test plants a link at `.shared.replaced` with no `shared` folder, which would hold the link refusal of
      `_replace_skill_dir` (`upgrade.py` line 520); that mutant (S6) survives, and this plan's wording of S6 is
      slightly broad.
    evidence: |-
      2026-12-12, the separate re-review of Story 165.1. Owner: steward Story 165.2, whose build takes it as a
      test-only addition (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:520
    severity: low
---

# 165.1: The upgrade duty moves BMAD by pinned refs: its pre-flight and its apply read v7

## Intent

`steward upgrade bmad-core` reads a v7 target and applies it at pinned refs. The 6.x duty wraps `bmad-method install
--action update`, reads `_bmad/_config/manifest.yaml` (gone on this tree since Story 164.2) and a curated release
catalog, and re-applies edited installer-owned files by a three-way merge against the packaged 6.x sources (the v7
package carries no skill source). After this Story:

- **Pre-flight** (`--target REF`, report-only): reads the module set (`docs/governance/bmad-module-set.toml`), the rows
  that move (every row on `bmad-code-org/BMAD-METHOD` by default, `--source NAME` to name others; one repository per
  run), and the target's records from a checkout of that repository at `REF` (`--target-tree DIR`, or fetched by `git`
  into a temporary folder at run time, never in a test). It reports each skill a target `retired.toml` renames or
  removes that the estate installs, each `_bmad/custom/<skill>.toml` key the target skill's `customize.toml` does not
  declare (v7's own `unknown-key` and table/value mismatch rules, so the override would stop rendering), each
  `[[bmod.config_questions]]` key with no row in `docs/governance/bmad-setup-answers.toml`, and each
  `migration-<n>.toml` the target ships that the installed records do not. A ref that is not a release tag or a full
  commit is refused, by the lock check's own rule.
- **Apply** (`--apply`), three forms, each on a committed tree, never on `main`, on a new review branch: the add form
  (`--target REF`) writes the moved rows' `ref` and skill names into the module set, runs the Skills CLI copy inside the
  locked `bmad-method` package (`node …/node_modules/skills/bin/cli.mjs add <repo>/<path>#<ref> -s <skills> -a <the
  seven> -y`, `DO_NOT_TRACK=1`, stdin closed), removes each retired name with the CLI's `remove`, and writes each
  moved row's `commit` from the lock; the restore form (`--restore`) runs `install --frozen-lockfile -a <the seven>`;
  the update form (`--update`) runs `update -p -y`. Each then runs the estate's setup step (`scripts/bmad_setup.py`,
  the tracked answers), stops when it fails, runs the override check (`scripts/bmad_override_check.py`) and stops on a
  render that halts or an override that fails, lays Skill Forge's folders from the conda package `pixi.lock` pins,
  and runs the lock check (`scripts/skill_lock_check.py`, the layout check of Story 164.9 with it) and stops on a
  finding, so an update that moves a skill to a ref no row names stops there. An apply whose installs change nothing
  is a refusal. `_bmad/custom/**` changes only by a rename the pre-flight named, the scripts
  `docs/governance/bmad-estate-scripts.toml` lists keep their bytes, and `_bmad/skf/**` keeps its bytes.
- **Removed**: the installer's argv and its environment resolution, the release-catalog reads, the STEWRD-CAP-1 traps that
  read a 6.x manifest, the STEWRD-CAP-11 `.bak` and snapshot reconcile and six-layer probe, the STEWRD-CAP-16 scan and three-way
  re-apply (with `_IDE_SKILLS_RELATIVE_PATH`, closing the 164.13 deferral at `upgrade.py:99`), and the STEWRD-CAP-17 shims.
  The four 6.x catalogs stay as tracked files, read by no steward code, marked archived, while pages and one test of
  the recipe skill cite them.

### Readings this Story makes

- "refuses … `main` as it does today": the 6.x apply has no `main` refusal of its own (read at build: it branches
  off `HEAD`); the refusal is added here in the form `estate.py:610` uses, and named in the evidence.
- "restores from the lock by the frozen form and moves a skill by the update form once Story 165.8 has allowed the
  two": the duty runs the package's Skills CLI as its own subprocess, which no session-hook row sees; Story 165.8
  allows the `npx` forms an agent types. Both forms are built here; the hook rows stay 165.8's.
- The add form edits the module set itself, so one apply leaves one reviewable diff: the refs, the lock and the
  folders. Skill names the target adds to a module are reported, not installed.
- `--target` keeps its name (its value is now a ref), so `estate_realize.py:349`'s call still parses; that its value
  is the conda version and not the module set's ref is Story 165.2's (its Surface names `estate_realize.py`).

### Deferrals of Story 164.13 this Story closes

- The second (`upgrade.py:99`): the re-apply that addressed `.claude/skills/<name>` is removed.
- The sixth (`_walk_files` raises on a loop of two links and on an unreadable folder): `OSError` around `os.scandir`
  and `entry.is_dir()` is caught and the entry read as no file, a test for each fixture.
- Of the seventh, the upgrade duty's and the shared module's guards: `.agents` or `.agents/skills` being a link
  (`skill_tree.py:92`), a harness folder being a link (`skill_tree.py:95`), a harness link that resolves nowhere being
  replaced (`skill_tree.py:139`), and the fingerprint reading a link to a file (`upgrade.py`, `_walk_files`). Each new
  test is shown red with its guard removed.

## Boundaries & Constraints

- Epic 165's HARD boundaries and the converted-tree rules: no network step in any test, no real apply, no installer,
  no edit of a `SPEC.md`, memlog, ledger or `tickets.toml`; capability amendments are handed to the lead.
- The duty count does not move; no verb is added; `prove-landed` (STEWRD-CAP-13) and its gate stay Story 165.2's.
- Provisioning's paths and refusals are Story 165.3's; Skill Forge's proof is Story 164.7's.
- `contract.md` and `failure-modes.md` live under `_bmad-output/`, where this lane commits nothing but this plan: their
  edits (and the `@next` fence of `release-cadence.md`, which `NEXT_REHEARSAL_ARGV` is held to) are handed to the lead
  as exact fragments, each proven on a scratch copy, for the wave branch's own conversion run.

## Acceptance Criteria

1. With fixtures, the pre-flight names a planted renamed skill, a planted removed skill, a planted override key the
   target does not declare and a planted question without an answer (`test_upgrade_preflight.py`).
2. The apply refuses a ref that is a branch name, a dirty tree and `main`, before any branch exists
   (`test_upgrade_apply.py`).
3. After an update that leaves a lock entry on a ref no row names, the apply stops at the lock check, naming the
   skill (`test_upgrade_apply.py`).
4. After an add apply on a fixture, the layout check (`scripts/skill_lock_check.py`) exits 0 (`test_upgrade_apply.py`).
5. An apply whose installs change nothing is a refusal (`test_upgrade_apply.py`).
6. `contract.md` lists every flag added or removed; `test_public_contract.py` passes when it reads the converted
   Spec folder (in place it errors at start and at end until Story 165.5 re-points it).
7. The how-to names the v7 route and no 6.x command.
8. No release catalog is written for a v7 target; the four 6.x catalogs are archived, not deleted.
9. The deferrals of Story 164.13 named above close, each new test red with its guard removed.
10. Both halves of steward's suite: no test id fails that did not at the start; lint-types exits 0.

## Binding

- spec-pyforge-steward STEWRD-CAP-196 (FR-70); amends STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-14 and STEWRD-CAP-15, retires STEWRD-CAP-16 and
  STEWRD-CAP-17 (the sentences are handed to the lead in the lane's amendments file).

## Verification

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, against the failing ids
  of the start commit.
- `pixi run --frozen -e pyforge-guild lint-types`, `skill-lock-check`, `steward-share-tree-test`,
  `bmad-override-check`; the resolver guard
  (`pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`).

## Result

Built on lane `v7-w2-steward-b` from the base `b04c01cc82`; nothing under `_bmad-output/` is committed but this plan.

- **Pre-flight** (`upgrade.py:1144` `build_preflight_report`): reads the module set, the rows that move (one
  repository) and the target's records from `--target-tree` or a `git` fetch at depth one (`GIT_TERMINAL_PROMPT=0`,
  `upgrade.py:761`); reports renamed and
  removed skills the estate installs (an unmoved row's skill or one the target still ships is not reported), override
  keys judged by the installed v7 rule (`upgrade.py:931`, `config_utils._validate_override_against_schema` loaded by
  path; a table rule and a note when it cannot load), questions without an answer, and new migrations. A branch ref
  is refused by the lock check's own `_is_pinned` (`upgrade.py:687`).
- **Apply** (`upgrade.py:1395`): the add form, `--restore` and `--update`, through the Skills CLI inside the locked
  `bmad-method` package (`DO_NOT_TRACK=1`, stdin closed, the Guild bin on its PATH); refuses `main`
  (`upgrade.py:1275`), a dirty tree, a branch ref, a blocking pre-flight, a missing CLI or node and a review branch
  that exists before any branch; writes the moved rows' ref, skills and commit (`upgrade.py:1308`), the commit only
  when no step stopped; runs setup and the override check, lays Skill Forge, and
  stops at the lock check (`upgrade.py:1555`). An apply that changes nothing is `zero_diff`, trap 12, not ok
  (`upgrade.py:1264`), and the command exits 1 on it. `_bmad/custom/**` may change only by a named rename
  (`upgrade.py:1363`); the listed scripts and
  `_bmad/skf/**` keep their bytes.
- **Removed**: the 6.x installer drive, catalog reads, reconcile, three-way re-apply and shims; the parser loses six
  flags (`--catalog-dir`, `--installed-package-root`, `--installed-version`, `--installer`, `--no-shims`,
  `--package-root`) and gains five (`--source`, `--target-tree`, `--restore`, `--update`, `--skills-cli`), and
  `--target` is no longer required (by argparse introspection of the parser at the base and at the head). The four
  catalogs are archived in place (a first-line marker each): no steward code reads them, and one test of the recipe
  skill (`test_no_retired_bmad_skill_ids.py`) still checks their renames. The pin fan-out gains the module set's
  BMAD-METHOD ref as a site.
- **Acceptance**: 1 `test_upgrade_preflight.py:48`; 2 `test_upgrade_apply.py:180`, `:190`, `:202`; 3
  `test_upgrade_apply.py:238`; 4 `test_upgrade_apply.py:97`; 5 `test_upgrade_apply.py:253`, `:266`; 6 the contract
  edit is handed over, and on a scratch copy `test_public_contract.py` goes from 1 failed to 31 passed; 7
  `docs/how-to/upgrade-bmad-core.md`; 8 no catalog written, four archived; 9 below; 10 below.
- **Deferrals of Story 164.13 closed**: the second (no `_IDE_SKILLS_RELATIVE_PATH` in `upgrade.py`); the sixth
  (`upgrade.py:291` `_walk_files` reads `OSError` from `scandir` and `is_dir` as no file,
  `test_skill_writers_keep_one_tree.py:536`, `:546`); of the seventh, `skill_tree.py:92`
  (`test_skill_writers_keep_one_tree.py:559`), `skill_tree.py:95` (`:570`), `skill_tree.py:139` (`:580`) and the
  fingerprint of a link to a file (`:527`), each red with its guard removed.
- **Red first**: the new upgrade tests against the 6.x module: 62 failed, 7 passed; six guard mutations each red;
  the six-flag case red against 6.x; the runbook gate's old loader red when run alone (`ModuleNotFoundError`).
- **Red first, the review's fix**: each of the 20 test ids the fix adds to `test_upgrade_apply.py`, and the blocking
  pre-flight test it extends, red with its rule removed (21 mutants, each run alone against its test, the edit then
  reverted); the fetch test (`test_upgrade_preflight.py`) red on the untouched code. Then the review's 18 surviving
  mutants against the six upgrade test files: 17 killed; S6, the link refusal inside `_replace_skill_dir`
  (`upgrade.py:520`), survives as a redundant second fence: the lay step's `skill_tree.refuse_write` refuses the same
  link first, and `_remove_path` unlinks a link and never follows it.
- **Bar** (exit codes from files; re-run after the review's fix, on `bcdd1bc4c5`): `pyforge-steward-test` 1 (1 failed,
  2740 passed, 4 skipped; the same one id as at start,
  `test_upgrade_native_path_spot_checks.py::test_catalog_argv_cited_in_tracked_install_matrix`, Story 165.5), its
  second segment 0 (33 passed); `pyforge-steward-live-test` 1 (44 failed, 2042 passed, 4 skipped, 49 errors; the same
  93 ids as at start, none new, none repaired), its second segment 0 (74 passed). The live half's pass count is 74
  below the start because the 6.x tests left with the 6.x code they tested, and 21 above the first build's 2021 by
  the fix's tests. The six upgrade test files: 115 passed (94 before the fix). `lint-types` 0, the resolver guard 0,
  `test_skf_steward_skill.py` 0 (8 passed; no anchor moved: the compiled skill cites no `upgrade.py` line and
  `cli.py` is untouched by the fix). At the first build also: `skill-lock-check` 0, `steward-share-tree-test` 0,
  `bmad-override-check` 2 (could not run, as at start: `_bmad/render/.gitignore` is missing).
- **Also in this change**: the compiled steward skill is re-anchored in place at 0.1.7 (its two cli.py anchors red in
  the live half until then); the station cheat sheet is regenerated; four pages citing `cli.py` are re-verified.
- **Reviews and `done`, 2026-12-12 (the lead session).** Two rounds of separate review, so `review_loop_iteration` is
  2. The first, on the lane's head `6e822671ad`, sent the Story back on two findings (S1 and S2 above). The fix lane's
  head `06b142f56e` (five commits on `6e822671ad`) passed the second, a narrow re-review.
  First round, as the reviewer took the measures: the package half exit 1 with 1 failed and 2,740 passed; the live
  half 44 failed and 49 errors, the same 93 ids as the builder's list; a check against the base over 94 ids, equal;
  `lint-types` 0; `skill-lock-check` 0; the store guard 15 passed; 33 of 51 mutants killed (the 18 that survived are
  S1); the 94 tests pass with the network unreachable; the contract edits proved on a scratch copy (1 failed, then 31
  passed); 17 of the 18 Spec pairs occur once (the 18th follows lane 164.13's STEWRD-CAP-15 amendment); the how-to matches
  the code. Second round, on `06b142f56e`: 17 of the 18 surviving mutants now die; S6 (`upgrade.py:520`, the link
  refusal in `_replace_skill_dir`) survives as a redundant second fence; S2 is cleared (the parser loses six flags,
  gains five, and `--target` is no longer required, by introspection); the scope is clean (12 files; the comment
  commit changes comments only, by an AST compare; `cli.py` is untouched by the fix); the package half exit 1 with the
  same single id; the live half exit 1 with the same 93 ids; `lint-types` 0; the skill anchors 8 passed; the six
  focused files 115 passed. The review does not map the 93 live ids to the Stories that repair them.
  Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
  (Recommended)' (they are not the operator's words): (1) STEWRD-CAP-16 and STEWRD-CAP-17 are retired and their oracle-map rows
  edited together, as the header of Epic 165 says this Story does. (2) STEWRD-CAP-37's success is restated, since it names
  `--installer`, which the parser rejects. (3) `release-cadence.md` steps 2 to 4, `docs/governance/realization-register.yaml`
  lines 6 to 8, 16 and 18, and `estate_realize.py:349` go to Story 165.2 by an amendment to its Surface and Then.
  (4) The four 6.x catalogs stay archived in place, since a test of the recipe skill
  (`test_no_retired_bmad_skill_ids.py:189`) globs them; the "read by no code" line of
  `data/bmad_core_releases/__init__.py` is corrected, in the fix. (5) `module-set-ref:bmad-method` stays under
  STEWRD-CAP-12. (6) The in-place content edit of the compiled steward skill at 0.1.7 is accepted with this recorded note;
  Story 165.10's And, "the version folders already tracked are not edited", is to name this exception. (7)
  `estate_realize.py` passes the module set's own ref, `v` and the version read from `bmad-module-set.toml`: Story
  165.2's.
  What the close wrote, by the lead session's decisions above: the 18 current and proposed fragments of the lane's
  amendments file render in the Spec for STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-14, STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-17 and STEWRD-CAP-37,
  each capability under its own memlog decision line; the six edits of `contract.md`, with the `GIT_TERMINAL_PROMPT`
  sentence the re-review found true added to the environment prose; the six rows of `oracle-map.md` (STEWRD-CAP-9, STEWRD-CAP-11,
  STEWRD-CAP-15, STEWRD-CAP-16, STEWRD-CAP-17, STEWRD-CAP-196), where the STEWRD-CAP-9 note says "read by no steward code (the recipe skill's
  `test_no_retired_bmad_skill_ids.py` still globs them)" in place of the builder's "read by no code", to match the
  corrected line of the fix; the four edits of the `@next` section of `release-cadence.md`; and the section for v7 of
  `failure-modes.md`. This Story adds no `test_*.py` module (only the helper `upgrade_testkit.py`), so no oracle-map
  row is added for a new module. The deferral on the oracle-map row of `test_bmad_v7_conversion.py` closes: Story
  164.3's close put a STEWRD-CAP-194 row there that names the test. The Story's Surface in `epics.md` omits
  `release-cadence.md`, `oracle-map.md` and the compiled skill; this plan's Surface lists them.
  Landed on the wave's branch as `586b286b07` (the plan, `ready-for-dev`) to `59e6d11436` (the plan, in review).
  Stays open: twelve deferrals in this plan, four medium and eight low. Steward Story 165.2 owns five, scribe Story
  44.9 one, and six name no owner. The stale hashes of the `scripts/.spec-surface-baseline.json` rows for the files
  above move with the lead session's scoped stamp. The lead session runs `test_oracle_map.py` (it reads the v6 Spec
  path until Story 165.5 re-points it) and `test_public_contract.py` on the edited files; this close ran no test.
  `bmad-override-check` still exits 2 (could not run, as at the start). No operator-run proof is open.

## Spec Change Log

Handed to the lead, not applied here (this lane edits no `SPEC.md`): STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-12, STEWRD-CAP-14 and STEWRD-CAP-15
amended for the v7 route; STEWRD-CAP-16 and STEWRD-CAP-17 retired, superseded by STEWRD-CAP-196; STEWRD-CAP-37's success restated for the v7
rehearsal (the lead's call). Companion edits, each proven on a scratch copy: `contract.md` (the bmad-core row, the
environment prose and rows, two dependency rows), `oracle-map.md` (STEWRD-CAP-9, 11, 15, 16, 17, 196), the `@next` section of
`release-cadence.md` and a v7 section in `failure-modes.md`.

2026-12-12, after the review (sent back with two findings): S1, 18 of the review's 51 mutants survived the six upgrade
test files, behaviours this Story keeps (STEWRD-CAP-10, STEWRD-CAP-14, STEWRD-CAP-15) whose 6.x tests left with the 6.x code; the fix
ports 13 of those tests onto `upgrade_testkit` and adds 6 new (7 ids) and two assertions to the blocking pre-flight
test, and 17 of the 18 now die (S6 stays, a redundant fence). S2, this Result said the parser gains six flags; it gains
five, and `--target` is no longer required (corrected above). Folded in: the pre-flight's git fetch runs with
`GIT_TERMINAL_PROMPT=0`; the archive notes of the 6.x catalogs say no steward code reads them and name the one
recipe-skill test that does; the how-to's pre-flight sample is the run at `v7.2.1` it describes. No capability
sentence changes; `contract.md`'s environment prose gains `GIT_TERMINAL_PROMPT`, handed to the lead.

2026-12-12: `done`, closed by the lead session after two rounds of separate review (the first sent the Story back, the
second passed; `review_loop_iteration` is 2). The Result's last part holds the reviews, the lead session's decisions,
what the close wrote and what stays open. The Spec's capability sentences render by the memlog decisions of the same
day, and the companion files carry the edits handed over above. The deferral on the oracle-map row of
`test_bmad_v7_conversion.py` closes; ten deferrals from the two reviews are added, each with its owner Story where one
is named, and the release-cadence deferral gains its owner, Story 165.2. The Story's Surface in `epics.md` omits
`release-cadence.md`, `oracle-map.md` and the compiled skill, which this plan's Surface lists.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-14` (FR-14), `STEWRD-REQ-15` (FR-15) and `STEWRD-REQ-69` (FR-70). Restored on the evidence of `archive-v6/epics.md` line 11981, the archived Story 165.1's `**FR/AD:**` field: spec-pyforge-steward CAP-196; FR-70; amends or retires spec-pyforge-steward CAP-9, CAP-10, CAP-11, CAP-12, CAP-14, CAP-16 and CAP-17 and am
