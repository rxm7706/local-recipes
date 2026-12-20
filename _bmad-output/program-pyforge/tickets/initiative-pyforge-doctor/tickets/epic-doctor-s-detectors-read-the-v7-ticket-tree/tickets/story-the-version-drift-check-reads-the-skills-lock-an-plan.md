---
title: '83.9: The version-drift check reads the skills lock and the module records'
type: feature
ticket: 9
created: '2026-12-12'
status: done
story: 83-9-the-version-drift-check-reads-the-skills-lock-and-the-module-records
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_bmad_method.py", "pixi.toml", "docs/how-to/pixi-tasks.md", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-version-drift-check-reads-the-skills-lock-an-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/bmad-module-set.toml
  - skills-lock.json
  - recipes/bmad-suite/suite-members.yaml
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
warnings:
  - >-
    Built on doctor's earlier lane (`v7-w2-doctor-b` at `44e42b5adb`): Story 83.1 is reviewed, Story 83.6 is in its
    own review. This Story reads no planning-store path, so neither changes what it reads.
deferred:
  - summary: >-
      The retired-path guard reads only string constants, so a source that joins a retired path from parts escapes
      it: the version-drift check read `_bmad/_config/manifest.yaml` as `target / "_bmad" / "_config" /
      "manifest.yaml"` and carried no baseline row. This Story removes that read; the guard's blind spot stays.
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py` matches
      `RETIRED` literals inside one `ast.Constant`; the start commit's
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py` line 1458 joined the path from
      four parts and `retired_planning_path_baseline.json` holds no row for it.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:115
    severity: low
  - summary: >-
      Doctor's contract has no `Computed check sites` row for the `unevaluable` helper Story 83.6 added to
      `sources/chain.py` (`"kind": finding.check`), so `test_computed_sites_check_rows_equal_the_ast` reds once the
      public-contract test reads the converted contract (Story 83.12 moves its path).
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py`, pointed at the converted
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, reports
      "missing from contract.md § Computed check sites: sources/chain.py | unevaluable | finding.check" before and
      after this Story's change; neither `sources/chain.py` nor the contract's site rows differ from the start commit.
      2026-12-12, the separate review of Story 83.9. The review's run of the doctor contract test through a plugin
      showed this one failure and no other. At the close, on the wave's branch with Story 83.6 landed, the contract's
      `Computed check sites` section still holds no row for `sources/chain.py | unevaluable | finding.check`. Not this
      Story's; no owner Story is named.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4557
    severity: low
  - summary: >-
      A lock edit does not run doctor's live test of the version check in CI: steward's trigger map does not declare
      `skills-lock.json` for it.
    evidence: |-
      2026-12-12, the separate review of Story 83.9. `test_live_sources_bmad_method.py` reads `skills-lock.json`.
      Steward's `test_station_tests_trigger_map.py` maps that test at line 1793 (line 1795 in the review) to
      `_H["BMAD_SUITE_PINS"]` (line 1612), which lists `recipes/bmad-suite/suite-members.yaml`, `pixi.toml` and
      `_bmad/**` and not `skills-lock.json`. Remedy: declare `skills-lock.json` for the test and add it to the
      `doctor_live` path filter of `.github/workflows/pyforge-station-tests.yml`. Owner: the wave 2 integration change
      (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1793
    severity: medium
  - summary: >-
      Ten mutants of the version check's lock and record readers survive the Story's tests.
    evidence: |-
      2026-12-12, the separate review of Story 83.9. The survivors are M03 in `_read_skills_lock`, M06 in
      `_core_installed`, M25 in `_module_records`, M33 and M34 in `_lock_source_versions`, M41 and M46 in
      `_suite_packages`, and M11, M12 and M18, whose sites no kept note names. The functions start at lines 617
      (`_suite_packages`), 849 (`_lock_source_versions`), 1630 (`_read_skills_lock`), 1666 (`_core_installed`) and
      1688 (`_module_records`) on the wave's branch; the review gave each one line less. Owner: a doctor follow-up (no
      Story is named).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1630
    severity: low
  - summary: >-
      The installed-core reading compares only the oldest ref the lock holds, so core skills locked at mixed refs
      above the floor give a silent OK.
    evidence: |-
      2026-12-12, the separate review of Story 83.9. `_core_installed` returns one version for the BMAD-METHOD module
      skills, the oldest ref; a lock that holds one skill at an older release than the others, both at or above the
      floor, reports nothing about the older one. Owner: a doctor follow-up (no Story is named).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py:1666
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the v7 tree `bmad-method-version-drift` reads `_bmad/_config/manifest.yaml` for the installed core and
the built-in modules. v7's cleanup deletes that file, so the check gives one degraded WARN naming
`FileNotFoundError` and compares nothing: it cannot say whether the installed BMAD-METHOD meets `pixi.toml`'s floor.

**Approach:** read what is installed where v7 records it. The installed version of each BMAD-METHOD module is the
ref `skills-lock.json` locks its skills at; the module records are cross-checked against the lock; the suite's
watched set and installed versions follow the lock, the suite manifest and `pixi.lock` as the rulings the Story quotes
say. A lock that cannot be read is one `bmad-method-version-drift-unevaluable` WARN and no OK row.

### Readings this Story makes

- **The module records.** bmad-method 7.2.1 names a module's record in its `modules.yaml` (`record:` "the skill
  holding the module's [bmod] table: a bmod-* record that lists the module's skills, or, for a module of one skill,
  that skill itself"); its `installed.js` calls a module installed when its record skill is, and the core skill's
  `bmod_utils.skill_module_version` reads a module's version from that record's `bmod.toml`. v7 setup
  (`.agents/skills/bmad/scripts/setup.py` `stage_bmad`) writes under `_bmad/` only `scripts/`, `<code>/scripts/`,
  `render/`, `custom/` and `config.toml`, whose `[modules.<code>]` tables hold setup answers and no version, and
  which has no table for a module with no question (toolsmith). So "the module records" here are the `[bmod]` tables
  (`code`, `version`) of the record skills under `.agents/skills/`: `bmod-core-tools`, `bmod-method`,
  `bmod-toolsmith`, `bmod-tea`, and `bmad-creative-agent-director` and `bmad-founder-agent-advisor` (creative and
  founder are modules of one skill, each its own record, each at 7.2.1). The Story's "under `_bmad/`" is not borne
  out by 7.2.1; `_bmad/config.toml` is not read.
- **The installed BMAD-METHOD version.** Each module's installed version is the ref the lock holds its skills at; the
  module is the folder a BMAD-METHOD skill's `skillPath` names (`skills/<code>/<skill>/SKILL.md`). DOCTOR-CAP-1 and DOCTOR-CAP-2
  compare the oldest of those with the floor and with npm's latest; the evidence lists each module's ref. Steward's
  lane for Story 165.3 reads the applied core from `.agents/skills/bmod-core-tools/bmod.toml`; on a tree where the
  record agrees with the lock the two readings give one number (7.2.1 here). Where they disagree this check reports
  the divergence WARN and compares the lock's ref, because the Story's Then drives "installed" by the lock ("the same
  floor with a lock at `v7.1.0`").
- **Divergence.** One `bmad-method-manifest-divergence` WARN (the code is kept: `bmod.toml` is v7's module manifest,
  `bmod_utils.MANIFEST_NAME`) names a module the lock names (by a BMAD-METHOD skill's folder or by a `bmod-<code>`
  record skill) that no record holds, a record the lock does not name, a record whose version is not its own lock
  entry's release, and a `bmod.toml` that cannot be read. A skill folder with no `[bmod]` table, every estate skill
  among them, is no record.
- **The watched suite.** The union of the `bmad-*` pins and the active manifest members also takes each member whose
  recipe maps it to a lock source; every member `suite-members.yaml` marks deprecated leaves the set, a pinned one
  included (rulings (aq), (ar)). A lock-sourced member's installed version is its locked tag (ruling (z): bmad-loop at
  `v0.13.2`, while its conda package in `pixi.lock` is 0.12.0 for marshal's floor); any other member's is its
  `pixi.lock` pin (ruling (y): Skill Forge 12.0.0); a tree with neither falls back to the environments'
  `conda-meta` file names, as before.
- **The store adapter.** This check reads no planning-store path, so it does not extend `sources/store.py`; it builds
  its own unevaluable WARN, because the adapter's names the planning store.

## Boundaries & Constraints

**Always:** read only tracked files and the read-only package source; show each new or restated test red first; read
every verdict from its exit code; keep the check's codes that other readers parse (`fleet_picture.py`).

**Never:** run `bmad setup`, an installer, the Skills CLI or a Skill Forge compile; reach the network in a test or in
this build's runs of the check; edit a `SPEC.md`, a memlog, a ledger, a `tickets.toml` or a Dream.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.9 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-13 and DOCTOR-CAP-14 (amended 2026-12-06); DOCTOR-CAP-15 and DOCTOR-CAP-16 realized with no text
  change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the doctor drift unit tests; the check itself on the lane, with the network refused; doctor's three
suites compared by failing test id with the start commit (`44e42b5adb`); `lint-types`; the planning-store guard; the
retired-path guard.

## Result

Built on `v7-w2-doctor-c` from `44e42b5adb`. `sources/bmad_method.py` no longer reads `_bmad/_config/manifest.yaml`:

- DOCTOR-CAP-1 and DOCTOR-CAP-2 compare the oldest ref `skills-lock.json` holds a BMAD-METHOD module's skills at; DOCTOR-CAP-1's evidence
  gains `locked_refs`, one ref per module.
- A lock that is absent, is not JSON, holds no `skills` table, has an entry with no source and ref, names no
  BMAD-METHOD skill or locks one at a ref that is not a release tag is one `bmad-method-version-drift-unevaluable`
  WARN with `unevaluable: true` (`models.is_gather_failure` reads it as a failed gather) and no other row.
- `bmad-method-manifest-divergence` keeps its code and compares the `[bmod]` records with the lock.
- The suite pass's watched set and installed versions follow the readings above.
- The task description in `pixi.toml` and `docs/how-to/pixi-tasks.md` say what the check reads; `pixi.lock` is
  unchanged and `environment.yaml` (an export of `[feature.build]`'s dependencies) carries no task text.
- The contract's check-code row gains the unevaluable code, and its inputs row names the v7 inputs.

Each Then has a test shown red against the start commit's source, then green:

- (a) `test_a_v7_2_0_floor_and_a_lock_at_v7_2_0_reports_nothing`
- (b) `test_the_same_floor_with_a_lock_at_v7_1_0_is_the_drift_warn_naming_both`
- (c) `test_a_lock_naming_a_module_no_record_holds_is_the_divergence_warn`
- (d) `test_an_estate_skill_folder_no_lock_names_raises_nothing`
- (e) `test_a_member_the_suite_manifest_no_longer_lists_as_active_is_not_watched`
- the offline case: `test_the_offline_case_degrades_silently_on_a_v7_tree`
- the And: `test_the_check_on_this_tree_reads_the_skills_lock_and_names_no_manifest_yaml`, a live-tree test
- the unevaluable cases: `test_a_missing_lock_is_one_unevaluable_warn_and_no_ok_row` and
  `test_an_unreadable_lock_is_one_unevaluable_warn_and_no_ok_row`
- rulings (y) and (z): `test_skill_forge_s_installed_version_is_its_pixi_lock_pin` and
  `test_bmad_loop_s_installed_version_is_its_locked_tag_not_its_conda_pin`

Nine rule-level reverts, each on a scratch copy of the new source, turn their own tests red.

On this tree, with the network refused, the check reports one OK row: "installed bmad-method 7.2.1 meets
pixi.toml's declared floor >=7.2.1". `locked_refs` lists v7.2.1 for core-tools, creative, founder, method and
toolsmith; the six records agree with the lock. The start commit's source on the same tree gave one degraded WARN,
`FileNotFoundError` on `_bmad/_config/manifest.yaml`.

### Fix after review, 2026-12-12

The separate review sent the Story back with one finding: `sources/bmad_method.py`'s new
`class _Unevaluable(Exception)` was not rooted at `pyforge.core.errors.PyforgeError`. Commit `14a4c835e0` imports
`PyforgeError` from `pyforge.core.errors` after `import yaml` and makes it `class _Unevaluable(PyforgeError,
Exception)`, as `sources/writer_lock.py`'s `_Unevaluable` is; nothing else changes. No other class in the Story's
diff (`44e42b5adb..cb461df04e`) subclasses a builtin exception, and none of its code launches a child process.

- Red, at `cb461df04e`: `pyforge-core/tests/meta/test_station_exclusions_only_shrink.py` exits 1 (1 failed, 17
  passed); `test_unreparented_roots_equal_the_pins` names two new entries,
  `pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py::_Unevaluable` and
  `pyforge-steward/src/pyforge/steward/skill_tree.py::SkillWriteRefused`.
- After the fix, at `14a4c835e0`: the same test still exits 1 (1 failed, 17 passed), naming only steward's
  `SkillWriteRefused`, which another Story's lane is fixing; it names no doctor file. Both runs used
  `.pixi/envs/pyforge-guild/bin/python -m pytest ... -p no:cacheprovider -n 0`, since the lane has no
  `pyforge-core` environment.

At `14a4c835e0`, each read from its exit code:

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` (doctor's package half): exit 0, 3052 passed, the
  review's count at `cb461df04e`.
- `tests/unit/test_sources_bmad_method.py`, `tests/unit/test_live_sources_bmad_method.py` and
  `tests/meta/test_source_independence.py` under doctor's package: exit 0, 323 passed, the review's count.
- `tests/meta/test_no_source_reads_a_retired_planning_path.py`: exit 0, 10 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build, on `44e42b5adb..cb461df04e`, sent the Story back on one
finding: `class _Unevaluable(Exception)`, new with the Story, was not rooted at `PyforgeError`, and core's
`test_unreparented_roots_equal_the_pins` named it at the head and not at the start. The fix (`14a4c835e0`, landed as
`6e389a079b`; the section above holds its runs) roots it as `sources/writer_lock.py` roots its own. The lead session
accepted the fix by its own mechanical check and ran no re-review, since the fix is the review's own two lines and the
review budget of the operator's ruling (bx) was spent; `review_loop_iteration` is 1.

Measures, as the review took them: every Then met on fixtures through `gather` and the sources CLI, offline and with
the network refused (`unshare -rn`); the And on the real tree (one OK row, installed 7.2.1 meets the floor `>=7.2.1`);
85 tests red against the start source; 53 mutants, 43 killed and 10 survived (the two new deferrals hold the survivors);
the package half 3052 passed; the live half the same 106 ids at both ends; `tests/scripts` the same 5 ids; the store
guard 16 passed; `lint-types` exit 0; the doctor contract test through a plugin 1 failed, the deferred row of
`chain.py:4557`. The reading that module records are the `[bmod]` tables under `.agents/skills/` is right (installed
`bmad-method` 7.2.1's `modules.yaml`, `installed.js`, `bmod_utils.py:508` and `setup.py:2742`), and the six records agree
with the lock. The Story's own words, records "under `_bmad/`", cannot be met as written (`epics.md:4985`).
The builder's hand-back adds: `modules.yaml` names bmad-loop's record
`bmod-bmad-loop`, which this tree does not hold; TEA's conda pin is 1.27.2 against 4.10.3 locked; bmad-loop's conda
pin is 0.12.0 against 0.13.2 locked; and a speed test of the suite pass is red at the start and at the head (medians of
5.34 s and 7.44 s against a 5.0 s budget; the source's own gather runs 0.057 s, then 0.23 s of CPU).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):

- A record that cannot be read is a named `bmad-method-manifest-divergence`, kept (the reviewer agrees).
- The installed core is the lock-driven reading in doctor. Steward Story 165.3 reads `bmod-core-tools/bmod.toml`; both
  give 7.2.1, and a disagreement surfaces as the divergence. Settled.
- The builder's direction for DOCTOR-CAP-13, DOCTOR-CAP-14 and DOCTOR-CAP-16's success line is right, but their exact sentences are in no
  note kept after the review. DOCTOR-CAP-14's tag reads built, because the clause it tags is true as built. DOCTOR-CAP-13's tag stays
  unbuilt: its text says records under `_bmad/` and an unreadable record is an unevaluable WARN, and the built code
  reads `[bmod]` tables under `.agents/skills/` and names an unreadable record as a divergence. The sentences are left
  for the lead session.
- The lane was landed by cherry-pick, 9 commits, `319eeea966` (the plan, `ready-for-dev`) to `7670412ede`. One conflict,
  in the stamp of `docs/how-to/pixi-tasks.md`, took the lane's lines; the page is generated from `pixi.toml`.

Not met as the Story's text says: its Then for records "under `_bmad/`" (above). Not read by the check: `_bmad/skf/VERSION`,
`_bmad/_config/skf-manifest.yaml` and the bmb block of `_bmad/config.yaml`, which are tracked. Two cases report
nothing: with the lock unevaluable, a `bmad-method-floor-unparseable` finding is dropped; and with no `pixi.lock`, a
pinned member and no conda-meta, the suite pass reports nothing (the fail-open of DOCTOR-CAP-4). The spec-surface baseline
hashes of three doctor files move with the lead session's scoped stamp.

Stays open: five deferrals in this plan, one medium (the trigger map, the wave 2 integration change) and four low. No
operator-run proof is open.

## Spec Change Log

- 2026-12-12: written at in-progress by the build session.
- 2026-12-12: moved to in-review by the build session; two findings outside the surface recorded under `deferred:`.
- 2026-12-12: fixed after review by a fix session: `_Unevaluable` rooted at `PyforgeError` (`14a4c835e0`); the two
  deferrals' severity is `low`; status stays in-review.
- 2026-12-12: `done`, closed by the lead session after one separate review; its one finding was fixed, and the fix
  was accepted by the lead session's mechanical check with no re-review (`review_loop_iteration` is 1). The Result's
  last part holds the review, the lead session's decisions and what stays open; three deferrals are added and one
  of the plan's own gains the close's note.

</intent-contract>

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-15` and `DOCTOR-CAP-16`. Restored `DOCTOR-CAP-15` on `archive-v6/epics.md` line 4991: Story 83.9's `FR/AD` line names `CAP-15`; `DOCTOR-CAP-16` on `archive-v6/epics.md` line 4991: Story 83.9's `FR/AD` line names `CAP-16`.
