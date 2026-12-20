---
title: '83.6: The story spec readers read build plans and story files, the flag gate among them'
type: feature
ticket: 6
created: '2026-12-12'
status: done
story: 83-6-the-story-spec-readers-read-build-plans-the-flag-gate-among-them
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/burn_down_audit.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/frontmatter_duplicate_keys.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "scripts/flag_gate_check.py", "scripts/flag_rule.py", "scripts/flag_rule_baseline.py", "scripts/flag_inventory.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_frontmatter_duplicate_keys.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py", "tests/scripts/test_flag_gate_check.py", "tests/scripts/test_flag_rule.py", "tests/scripts/test_flag_inventory.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "docs/how-to/run-a-deferral-burn-down.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-story-spec-readers-read-build-plans-and-stor-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - scripts/bmad_v7_convert.py
warnings:
  - >-
    Built on doctor Story 83.1's lane (`v7-w2-doctor-a` at `ceeb4a0fc4`, merged here), which is in its own review; a
    public name of the store adapter it renames there changes the readers here.
deferred:
  - summary: >-
      The flag inventory reads every CAP as unresolved on the converted tree: Doctor's capability join still reads
      epics.md and story specs from each station's v6 planning folder, which the conversion removed
    evidence: >-
      `scripts/flag_inventory.py` calls the join's `canonical_epics` with the v6 project folder and passes the v6 specs
      folder as `story_specs_dir`; `_canonical_epics` lives in
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py` (doctor Story 83.2) and the citation
      join in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` (doctor Story
      83.3). A run on the converted tree exits 0 with every station's CAP rows unresolved and 0 runtime CAPs with no
      flag. Repair: doctor Stories 83.2 and 83.3 move the join to entries, plans and story files; this inventory
      then passes the initiative instead of the v6 folders.
      2026-12-12, the separate review of Story 83.6. The generated pages under `docs/governance/flag-inventory/` are
      the pre-move generation and are regenerated after doctor Stories 83.2 and 83.3 move the join. The builder's note
      on the wave's amendments (item 67) names the owner as doctor Story 83.12 or 83.2; that note is not applied on
      the wave's branch, so the owner stays as written here.
    location: scripts/flag_inventory.py:680
    severity: medium
  - summary: >-
      frontmatter-duplicate-keys FAILs 24 keys in 17 plans of the first conversion's output (16 doctor, 1 mason): that
      run appended type, ticket and status after a multi-line flow-style context list that already held type and
      status
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-frontier-decomposed/tickets/story-health-scoring-plan.md`
      holds `type:` at lines 3 and 16 and `status:` at lines 5 and 18 on this lane's tree, the provisional base's run
      of `scripts/bmad_v7_convert.py` (steward Story 164.3); the plan's Result lists all 17. No doctor or mason Story
      wrote them. The lead measured on 2026-12-12 that the corrected conversion on the wave's branch (`fa49527c64`)
      writes no repeated key (the lead's own scan of 2,209 story files and plans found none). Owner: the lead, who
      runs the check at this lane's landing; the first run's defect in the conversion script is a low steward
      deferral.
      Closed on the wave's branch, 2026-12-12: line 16 of this plan now reads `warnings: []`, and the lead session's
      scan of 2,209 story files and plans on `fa49527c64` found no repeated key. The first conversion run's defect in
      the conversion script was corrected there, so no steward deferral is added for it.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-frontier-decomposed/tickets/story-health-scoring-plan.md:16
    severity: low
  - summary: >-
      The flag gate FAILs flag-missing on the converted plans of doctor Stories 84.3 and 84.4: each reads type
      feature with neither a flag block nor the Story's flag-exempt value, which the conversion's placeholder drops
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/story-ticket-trace-fails-a-pull-request-once-its-count-plan.md`
      and the spec-lint plan beside it, line 3 `type: feature`, status blocked, minted after the rule date so no v6
      row covers them and none is added (ruling (an)). Each Story's text in
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md` carries
      `**Flag:** flag-exempt: detector-or-gate`; the conversion writes a placeholder plan with title, type, ticket and
      status only (`scripts/bmad_v7_convert.py:783-787` at the wave tip `fa49527c64`, as the lead read it), and the
      corrected conversion still writes them so. Owner: the lead, who adds `flag-exempt: detector-or-gate` to both
      plans in its own commit when this lane lands and checks it with the gate (the lead's decision, 2026-12-12); the
      conversion's dropped Flag line is a low steward deferral.
      2026-12-12, the separate review of Story 83.6. Closed on the wave's branch, 2026-12-12: the lead session's
      commit `a69f09df19` adds `flag-exempt: detector-or-gate` at line 4 of this plan and of the spec-lint plan beside
      it, and the gate judged both. The conversion's placeholder still drops the Flag line; it has its own entry at
      `scripts/bmad_v7_convert.py:783`.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/story-ticket-trace-fails-a-pull-request-once-its-count-plan.md:3
    severity: low
  - summary: >-
      The pixi task descriptions of burn-down-audit-check, frontmatter-duplicate-keys-check, flag-gate-check and
      flag-inventory still describe story specs under planning-artifacts/specs
    evidence: >-
      `pixi.toml` tasks at lines 1599, 1603, 1679 and 1691; `pixi.toml` is not on this Story's Surface, and
      `docs/how-to/pixi-tasks.md` is generated from it.
      2026-12-12, the separate review of Story 83.6. The builder's note names steward Story 164.16's `pixi.toml`
      change as the place to repair the four task descriptions.
    location: pixi.toml:1679
    severity: low
  - summary: >-
      The flag gate passes a store whose initiatives hold no epic: it judges 0 stories and exits 0, a pass over
      nothing; it should exit 2 (unknown) when the store lists no story at all, as it does for a store it cannot read
    evidence: >-
      `scripts/flag_gate_check.py` `subjects` (line 320) lists nothing for initiatives with no epic, and `run_tree`
      (line 1237) reports `ok` with `specs_judged: 0`; a kit-built store of `doctor` and `guild` with no epic exits
      0 (the fix session's probe, 2026-12-12). One station with no epic is normal (the guild's has none); a whole store
      with no story is not. The code is left alone (the fix brief). Owner: doctor's next Story on the flag gate (none
      is minted).
      2026-12-12, the separate review of Story 83.6. The review gave this low; it stays medium here, the higher of the
      two. The lead session's decision of 2026-12-12 gives the owner as the wave 2 integration change, not a doctor
      Story: exit 2 (unknown) when `subjects` lists no story at all, a test red first. No doctor Story is minted.
    location: scripts/flag_gate_check.py:320
    severity: medium
  - summary: >-
      The baseline's --convert keeps nowhere a v6 row that names a story another v6 row already names: it is neither
      in converted_from nor listed as dropped, and the report counts stories, not rows
    evidence: >-
      `scripts/flag_rule_baseline.py:85` keeps the first row for a story (`converted.setdefault`), and `main` prints
      the stamped stories as "N of M v6 rows name a story". Moot on the live baseline: 1,142 rows stamped and 6
      dropped make all 1,148 (`docs/governance/flag-rule-baseline.json`), and the stamp refuses a second run. No test
      pins which row is kept; one is not written, since it would pin a row lost silently. Owner: doctor's next Story
      on the flag gate.
    location: scripts/flag_rule_baseline.py:85
    severity: low
  - summary: >-
      Marshal's dispatch consults the flag gate with a v6 story spec path; the gate now judges only a story of the
      planning store and answers any other path with exit 2 (unknown), which dispatch reports as MRS-DISP-052
    evidence: >-
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:848` runs `flag_gate_check.py --spec`
      on the path `core/dispatch.py` `resolve_story_spec_path` (line 209) finds under the v6 specs folder;
      `scripts/flag_gate_check.py:1191` refuses a path that is not a subject. Owner: marshal Story 139.2 (factory
      dispatch runs one ticket on the v7 build contract), which passes the plan's path.
      2026-12-12, the separate review of Story 83.6. Closed on the wave's branch, 2026-12-12: marshal Story 139.2
      hands the gate the ticket's declared plan path, `spec_path=ticket.declared` at `cli/dispatch.py:3267-3269`, and
      `_consult_flag_gate` is at line 834. The location is moved to the call.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:3267
    severity: medium
  - summary: >-
      The allowlist row of the baseline stamper still names --snapshot, which this Story replaced with --convert, and
      the flag-block page still describes the baseline as v6 story specs
    evidence: >-
      `scripts/spec_surface_allowlist.txt:43` reads "--snapshot once at the PR #1654 merge SHA";
      `scripts/flag_rule_baseline.py` has `--convert` and `--prune` only. `docs/reference/story-spec-flag-block.md`
      lines 30-37 describe the baseline as story specs at the ruling SHA (the page is the docs-currency red this
      Story adds). Owner: the docs-currency work that repairs the page.
    location: scripts/spec_surface_allowlist.txt:43
    severity: low
  - summary: >-
      The deferred-work follow-up-review check catches a read error of the ledger together with a store that cannot be
      reached, and reports one unevaluable finding for both.
    evidence: |-
      2026-12-12, the separate re-review of Story 83.6. `_followup_review_findings` catches `(store.StoreUnavailable,
      OSError, UnicodeDecodeError)` around the read of an initiative's `deferred-work-ledger.md`, reports one
      unevaluable finding carrying the error text and goes on to the next initiative. The re-review raised a low
      finding on this catch (it numbered it L6); its wording is in no note kept after the review, so only the code
      fact is recorded here. No owner Story is named.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4575
    severity: low
  - summary: >-
      The conversion script's placeholder plan for a Story with no v6 build record drops the Story's Flag line.
    evidence: |-
      2026-12-12, the separate review of Story 83.6. The placeholder at `scripts/bmad_v7_convert.py:783-787` writes
      title, type, ticket and status only, so a converted placeholder of type feature carries neither a flag block nor
      the Story's `flag-exempt` value and the gate fails it as `flag-missing`. The conversion ran once; the lead
      session's commit `a69f09df19` adds the line to the two doctor placeholders that needed it (Stories 84.3 and
      84.4). Owner: steward, whose Story 164.3 wrote the script (no Story is named for the repair).
    location: scripts/bmad_v7_convert.py:783
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the converted tree the story spec readers read nothing. `burn-down-audit` and
`frontmatter-duplicate-keys` list tracked v6 story specs, the follow-up-review check of `deferred-work` globs a v6
project's specs folder, and the flag gate and its inventory list v6 story specs; every one of those paths is gone, so
each reports an empty pass (or, for the gate, judges nothing and passes).

**Approach:** each reader lists a station's tickets through the store adapter of Story 83.1 and reads the same
frontmatter keys there. The adapter gains one public name, `ticket_files`, which lists the plans and story files of
an initiative without reading them, so one file that cannot be read hides none of its neighbours. A store the reader
cannot list is one `<source>-unevaluable` WARN through `store.unevaluable` (the gate: exit 2, unknown), never an
empty pass.

Ledger key: `83-6-the-story-spec-readers-read-build-plans-the-flag-gate-among-them`. Type / Effort / Deps: feature /
L / S-83.1 (built, in review; merged into this lane), steward:S-164.3 (built, in review; on the provisional base).
Flag: none, `flag-exempt: detector-or-gate`.

### Readings this Story makes

- **The subject.** `burn-down-audit` and `frontmatter-duplicate-keys` read every plan and story file of every
  initiative (`store.ticket_files`). The follow-up check and the flag gate read each entry's plan, or its story file
  when it has no plan (`store.entries`).
- **A story file's build type.** A story file's `type` names the ticket's kind (`story`, `spike`, `bug`); the build
  type its v6 story spec declared is kept as `v6_type`. The flag rule reads a plan's `type`, and a story file's
  `v6_type`, as the build type (this plan's reading of ruling (ag)).
- **The flag-rule baseline is stamped once in the v7 form.** The Story's And asks for one stamp with each added row
  justified against the v6 baseline. `scripts/flag_rule_baseline.py --convert` carries each v6 row to the story the
  gate judges for the entry of the same station whose `v6_key` names the row's file, records the v6 row beside it
  (`converted_from`), and refuses a second run. 1142 of the 1148 v6 rows name a story; 6 name none and are dropped
  (three `-2` duplicates, of atlas 10.5 and of mason 2.5 and 5.4; marshal's wave probes 33.8 and 33.9; and steward's
  dated 12.1 copy). No row is added. `--prune` drops a row whose file is gone, and its `converted_from` entry with it.
- **A carrying row written before the move.** The 212 done plans flagged for a follow-up review are carried on the
  converted ledgers by rows whose `source_spec:` names `spec-<v6_key>.md`, the v6 file of the plan; none names the
  plan's own file. A row carries a plan when its `source_spec:` names the plan's file, or the v6 file of its entry.
- **The gate reaches the store through Doctor's adapter** (DOCTOR-CAP-104: every script Doctor's chain holds reaches the
  store through one adapter), imported only when it lists tickets, with the checkout's Doctor source as fallback as
  the inventory loads Doctor's join. The adapter reads and judges nothing; the gate still judges.
- **The inventory.** Its story list, landed status and warned list read entries, plan statuses and story files. Its
  open Specs are the Spec folders of each station's initiative. Its capability rows read `epics.md` and story specs
  through Doctor's capability join, which Stories 83.2 and 83.3 move; those reads stay and are a deferral.
- **`built` is not landed for the inventory.** The gate judges a `built` plan as a `done` one (the Story's Then); the
  inventory's landed join, which asks whether a story's code is on main, reads `done` only (ruling (aw): `built` is
  its own count, never `done`).

## Boundaries & Constraints

**Always:** reach the store only through `pyforge.doctor.sources.store`; build every fixture tree with
`pyforge.testing_kit.ticket_store`; show each new or restated test red first; read every verdict from its exit code.

**Never:** move a source another Story of Epic 83 owns (the rest of `deferred-work` is Story 83.7's; Doctor's
capability join is Stories 83.2, 83.3 and 83.14's); edit a `SPEC.md`, a memlog, a ledger, a `tickets.toml` or a
Dream; touch the adapter's own join of story file and plan (Story 83.2).

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.6 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-103 and DOCTOR-CAP-86 (amended 2026-12-06), DOCTOR-CAP-104; FR-19, FR-36;
  spec-feature-flag-governance FTFLAG-CAP-1, FTFLAG-CAP-2 and FTFLAG-CAP-7 keep their text; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** each Then and And command, read from its exit code; doctor's three suites and `scripts-lib-test`
compared by failing test id with the start commit (the merge of Story 83.1's lane).

## Result

Built to in-review on `v7-w2-doctor-b`, on the merge of Story 83.1's lane (`adb17e2871`). Each new or restated test
was run red against the code as it stood (the logs are the build session's, not tracked).

**Commits:** `4047569266` this plan; `4f5cf36583` the adapter's `ticket_files`; `1f5f8a7498` the burn-down audit and
the duplicate-key check; `86c0ecd6c1` the follow-up-review check; `bd6be149e4` the flag gate, the flag rule and the
baseline stamped once; `8307abaf16` the flag inventory; `687848887b` the burn-down blocking step's fixture;
`3160545db9` the how-to; `8150e0a589` the contract; `e628b2205b` the oracle's gap list.

**Then, and the test that holds each** (doctor tests under `tests/unit/`, scripts tests under `tests/scripts/`):

- A `done` burn-down plan with an empty Audit table FAILs, one with a complete row passes:
  `test_sources_burn_down_audit.py::test_row_a_done_burn_down_story_whose_audit_table_has_no_complete_row_fails`,
  `::test_row_a_complete_audit_and_the_stories_it_does_not_judge_pass`, and the blocking step's
  `test_detectors_blocking_steps.py::test_detectors_blocking_burn_down_audit_step_reds_an_empty_audit`.
- A plan with a repeated frontmatter key FAILs: `test_sources_frontmatter_duplicate_keys.py::test_ac1_*`, `::test_ac2_*`
  and `::test_ac3_a_story_file_is_read_too`.
- A `done` plan flagged for a follow-up review that its initiative's ledger does not carry is
  `followup-review-uncarried`: `test_sources_chain_deferred_work.py::test_followup_review_uncarried_orphan_reports_fail`
  and the `test_followup_review_*` cases beside it (a v6 name carries only its own entry; another initiative's ledger
  does not clear; a story file is read).
- A `type: feature` plan with neither block nor exemption FAILs the gate, and a `built` one is judged as a `done` one:
  `test_flag_gate_check.py::test_a_post_rule_feature_with_neither_exits_1_with_one_fail_naming_the_spec_and_the_missing_block`,
  `::test_a_built_plan_is_judged_as_a_done_one_is`.
- An entry with no plan whose story file carries neither FAILs, and one with the block passes:
  `test_flag_gate_check.py::test_an_entry_with_no_plan_is_judged_from_its_story_file`, with
  `::test_a_plan_beside_its_story_file_is_the_one_judged` and `test_flag_rule.py::test_a_story_files_build_type_is_its_v6_type_not_its_ticket_kind`.
- No silent green: a tree the adapter cannot read is `unevaluable`, never an empty pass:
  `test_sources_frontmatter_duplicate_keys.py::test_ac3_a_tree_with_no_planning_store_is_one_unevaluable_warn`,
  `test_sources_burn_down_audit.py::test_a_tree_with_no_planning_store_is_one_unevaluable_warn` and
  `::test_row_a_store_with_no_plan_or_story_file_is_unevaluable`,
  `test_sources_chain_deferred_work.py::test_followup_review_a_tree_with_no_planning_store_is_unevaluable`; the gate
  is exit 2 unknown (`test_flag_gate_check.py::test_a_tree_with_no_planning_store_is_unknown_exit_2`,
  `::test_a_story_whose_adapter_cannot_be_loaded_is_unknown_exit_2`), and so are the stamper
  (`test_flag_rule.py::test_convert_with_no_planning_store_exits_2_and_writes_nothing`) and the inventory
  (`test_flag_inventory.py::test_a_store_that_cannot_be_read_exits_2_naming_it`).
- The baseline stamped once, each row justified against the v6 baseline: `test_flag_rule.py::test_convert_*`,
  `::test_each_live_row_is_the_story_of_the_entry_its_v6_row_names`.

**And, on the converted tree** (each read from its exit code):

- `burn-down-audit-check` exits 0: 2210 plans and story files read, warden Story 38.1's plan judged done with its 13
  Audit rows.
- `frontmatter-duplicate-keys-check` exits 2: 24 FAILs in 17 plans that the first conversion wrote on the
  provisional base, none this Story's to edit: 16 doctor plans, `epic-diagnose-prescribe/`
  (doctor-diagnose-target-prescribe, partition-findings, rank-the-actionable-partition, root-cause-naming),
  `epic-fleet-pulse/` (atlas-gather, cve-and-abandonment, doctor-monitor-fleet), `epic-pre-flight-check/`
  (credential-environment-hygiene, doctor-check-cli-wiring, package-scaffold, tri-state-checks, wrap-warden-s-engine)
  and `epic-the-frontier-decomposed/` (adoption-tracking, health-scoring, persistent-fleet-health, safe-upgrade-path),
  and mason's `epic-machine-checked-recipe-knowledge/` pointers-lint plan. They come from the first conversion's
  output, not from any doctor or mason Story. The lead measured on 2026-12-12 that the corrected conversion on the
  wave's branch writes no repeated key (the lead's own scan of 2,209 story files and plans found none), so none is
  left where this lane lands; the lead runs the check there. A deferral names the cause.
- `flag-gate-check` exits 1: 2210 stories judged, 0 warnings, 2 `flag-missing` FAILs, the conversion's plans of doctor
  Stories 84.3 and 84.4 (`type: feature`, no `flag-exempt:`): the conversion writes a placeholder plan for a Story
  whose build record is missing and drops the Story's Flag line, and the corrected conversion on the wave's branch
  still writes them so. The lead decided on 2026-12-12 to add each Story's `flag-exempt: detector-or-gate` to both
  plans in its own commit when this lane lands, and to check it with the gate. No baseline row accepts them: the v6
  baseline did not hold them.
- `docs-currency-check` exits 2, red by design on this branch, and this Story adds one row: 38
  `docs-currency-authored-stale` rows at the start (`adb17e2871`), 39 here. The new one is
  `docs/reference/story-spec-flag-block.md` (`verified: 2026-11-29`), three of whose sources this Story changed
  (`scripts/flag_rule.py`, `scripts/flag_gate_check.py`, `docs/governance/flag-rule-baseline.json`). The page is
  repaired with the docs-currency work (a deferral).
- `flag-inventory` exits 0, every CAP unresolved until Stories 83.2 and 83.3 move the join (a deferral).
- The retired-path guard is green with these rows removed: `scripts/flag_gate_check.py` planning-artifacts 2 to 0 and
  specs/spec- 1 to 0; `scripts/flag_rule.py` planning-artifacts 1 to 0 and specs/spec- 1 to 0;
  `scripts/flag_inventory.py` specs/spec- 1 to 0 and sprint-status 1 to 0;
  `sources/frontmatter_duplicate_keys.py` planning-artifacts 1 to 0 and specs/spec- 1 to 0. The inventory keeps its
  `planning-artifacts`, `epics.md` and `SPEC.md` rows (the join's inputs), and `sources/chain.py` keeps its rows
  (Stories 83.3 and 83.7 own the rest of that module).

**Suites:** doctor's three suites and `scripts-lib-test` give the same failing test ids at the end as at the start,
except one repaired id (`tests/scripts/test_flag_rule.py::test_the_live_atlas_block_is_flag`, restated to atlas Story
25.1's plan) and the oracle's stale gap, removed in `e628b2205b` and green on rerun. The failures held over from the
start are not this Story's. `lint-types` exits 0.

**Decisions left to the lead:** the gate now loads Doctor's store adapter at run time (its docstring said it imports
no station module, and now says it imports one, read-only). No Spec text changes: the governance Spec says the
evaluator ships outside every station package (`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md:57-58`), which
the gate still does; `built` is judged as `done` in the gate
and is not landed in the inventory; `dropped` is an ended status; a carrying row's `source_spec:` may name the
plan's v6 file; dup-keys and burn-down read the working tree, as the store adapter does, and the gate keeps reading
tracked files only.

**Fix after review, 2026-12-12.** A separate review sent the Story back on two items, F1 (the ticket-file listing
test could not fail on its rule) and F2 (the docs-currency red this Story adds was not named), and listed test gaps.
The fix session changed tests and this plan only: no product code changed, and no new test showed a defect in it.
Each new or restated test was run red first against a scratch copy of the code with the rule it pins mutated, then
green on this tree (the logs are the fix session's, not tracked).

- F1, `b3dd8d7fcc`: `test_sources_store.py::test_ticket_files_lists_every_plan_and_story_file_of_each_epic` builds
  the fixture with a second epic, listed after the first and sorting before it, that holds one plan, and asserts both
  epics' files in path order. Red with `store.py:408` reading the first epic only, and with the listing unsorted.
- F2: the docs-currency row is named under the And above. The counts are this session's:
  `python -m pyforge.doctor.sources docs-currency` in the doctor environment on a clone at `adb17e2871` (38) and on
  this lane at `44e42b5adb` (39), the one new row `docs/reference/story-spec-flag-block.md`.
- A plan or story file no entry names, `82ae299dc5`:
  `test_flag_gate_check.py::test_a_plan_or_story_file_no_entry_names_is_judged_on_its_own_as_a_story_of_its_initiative`.
  Red with the join check of the loop in `subjects` disabled (`flag_gate_check.py:342`): one story judged, exit 0.
- The import test, `2a051793be`: restated and renamed
  `::test_the_gate_names_one_station_module_the_store_adapter_loaded_dynamically_and_imports_no_other`. Red with a
  second dynamic import of another station module planted (`importlib.import_module` of a marshal module, and
  `__import__` of a name built from parts), each of which the old test passed.
- `built` judged as `done`, `ca54949c3a`, one test per site, each red with its site reading `done` alone:
  `::test_a_built_plan_is_the_latest_declaration_of_its_key_so_the_done_one_before_it_is_not_judged_on_its_defaults`
  (`flag_gate_check.py:554`),
  `::test_a_built_flagged_plan_whose_production_default_disagrees_with_the_overlay_is_one_fail_as_a_done_one_is`
  (`:843`) and `::test_a_built_flagged_plan_whose_verification_names_no_test_is_one_fail_as_a_done_one_is` (`:989`).
- Survivors closed, each red on its mutant: `302d913f2d` the test helper `_policy_rel` names the owning station's
  policy from the planning store's resolver, not from the gate (red with the gate's policy name changed, which the
  old helper passed); `49820b886c` the burn-down audit's and the duplicate-key check's WARN for a tree with no store
  carries the store's own reason (`burn_down_audit.py:165`, `frontmatter_duplicate_keys.py:179`), and the burn-down
  audit's WARN for an initiative it cannot list stands beside a FAIL (`burn_down_audit.py:208`); `05aa0f58dd` the
  follow-up-review check reads an entry's plan before its story file (`chain.py:4581`) and a ledger that is not
  UTF-8 is unevaluable beside the others (`chain.py:4575`); `49e38e8e69` the baseline's conversion records the day it
  ran (`flag_rule_baseline.py:91`); `8fc326f338` the gate's adapter loader retries once from the checkout's Doctor
  source (`flag_gate_check.py:303`).
- Deferred, each a `deferred:` entry above: `flag_rule_baseline.py:85` (low: a test would pin a row kept nowhere), a
  store with no epic judged as 0 stories and passed (medium), marshal's dispatch consulting the gate with a v6 path
  (medium) and the stale allowlist row and page (low). The entries for the repeated keys and the two `flag-missing`
  plans now name the lead at this lane's landing and the conversion, not doctor Story 84.2 or mason Story 52.2.
- Suites, by failing test id, at `44e42b5adb` and at `8fc326f338` (the fix's last test commit): doctor's unit leg
  exits 0, 3,029 passed, then 3,031 (the two new follow-up-review tests); `tests/scripts` in `pyforge-ci` exits 1
  with the same 5 failing ids, 2,105 passed and 111 skipped both times (the flag scripts' tests skip there);
  `scripts-lib-test` exits 1 with the same 8 failing ids, 1,470 passed, then 1,476. No id is red that was green at
  the start.
- **Surface note**, files for the lead's reconcile line: four files this Story changed are not on `surface:`,
  `docs/governance/flag-rule-baseline.json` (`bd6be149e4`, the baseline stamped once),
  `src/shared/packages/pyforge-doctor/tests/unit/test_sources_burn_down_audit_detectors_row.py` (`1f5f8a7498`),
  `tests/scripts/test_detectors_blocking_steps.py` (`687848887b`) and
  `src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py` (`e628b2205b`). The fix touched
  no file outside `surface:`.


### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build, sent the Story back on two findings, both narrow: F1, the new
test of the store adapter's epic listing could not fail (it built one epic, so a listing of the first epic only or one
out of path order passed); and F2, the docs-currency detector reds a page this Story adds, `docs/reference/story-spec-flag-block.md`,
which the Story's Result named in no line (38 reds at `adb17e2871`, 39 on the lane). A fix session on the same lane
(10 commits) took both and the review's test gaps, each code or test change shown red first. One narrow re-review of
the fix, by a second reviewer (agent `a72e27f2ea1a63219`), passed it; its text is not in a note kept after the review,
so only the verdict is recorded here. `review_loop_iteration` is 2.

Measures, as the review took them: each of the 18 Then tests red against the old sources; 53 of the 61 new or changed
tests red against the old code, the other 8 explained (they pin what the old code already did); the baseline's
`--convert` byte-identical to the build's stamp (1142 of the 1148 v6 rows carried, 6 dropped); the retired-path guard's
baseline loses exactly 8 rows in 4 files; the gate's dynamic import of doctor's store adapter accepted, with no Spec
change (the gate hosts the adapter and does not import a station's package). Suites by failing test id: doctor's unit
leg exit 0, 3,029 passed; the live leg's first segment the same 18 failed and 88 errors as the start, its second the
same 1; `tests/scripts` the same 5; `scripts-lib-test` 8 failed ids at the end against 9 at the start; 120 failing ids
at the start and 119 at the head, none new; `lint-types` exit 0; the store guard 15 passed; the retired-path guard 10
passed. Mutants: 69 runs, 50 killed and 19 survived; the fix closed most of the survivors, each now red on its mutant.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):

- The two doctor placeholders of Stories 84.3 and 84.4 carry `flag-exempt: detector-or-gate`, added by the lead
  session's commit `a69f09df19` and checked with the gate; the gate's check of the wave's branch judged 2,226 stories
  and failed none.
- The review's finding that the unlisted-plan loop of the gate had no test and its finding that the import test passed
  only through a blind spot of its own scan are closed by the fix (the two tests named in the lines above).
- The gate's pass over a store with no story (`flag_gate_check.py:320`) is left to the wave 2 integration change, as
  its deferral says; marshal's dispatch call is closed by marshal Story 139.2.
- The lane was landed by cherry-pick, 21 commits, `755b31a965` (the plan, `ready-for-dev`) to `8ddfc2a0f0` (the plan,
  with the fix). On the wave's branch the 10 doctor test files of this lane and Story 83.1's pass (656 passed), the 4
  files of `tests/scripts` in `pyforge-guild` pass (530 passed) and the store guard passes (15).

Contract: doctor's contract names the ticket-tree subjects of the three checks (commit `340da734da`, landed with the
lane); this close adds no row. The status tags of DOCTOR-CAP-86 (the deferred-work follow-up-review check) and DOCTOR-CAP-103 (the
burn-down audit) read built. The builder's sentence amendments for both capabilities are in no note kept after the
review, so their text is left for the lead session.

Stays open: seven deferrals in this plan, two medium (the flag inventory's join, doctor Stories 83.2 and 83.3; the gate's
pass over a store with no story, the wave 2 integration change) and five low. Three entries are closed on the wave's
branch (the repeated keys, the two `flag-missing` plans, and marshal's dispatch call), and the closing text sits in each.
The flag-inventory pages under `docs/governance/flag-inventory/` are the pre-move generation and are regenerated after
Stories 83.2 and 83.3. No operator-run proof is open.

## Spec Change Log

- 2026-12-12: written at in-progress by the build session.
- 2026-12-12: the baseline reading changed to one stamp in the v7 form (the Story's And); built to in-review.
- 2026-12-12: fix after review (F1, F2 and the review's test gaps), tests and this plan's text only; back to in-review.
- 2026-12-12: `done`, closed by the lead session after one separate review and one narrow re-review that passed it
  (`review_loop_iteration` is 2). The Result's last part holds the reviews, the lead session's decisions and what
  stays open; two deferrals are added and six of the plan's own gain the review's and the lead session's notes.

</intent-contract>
