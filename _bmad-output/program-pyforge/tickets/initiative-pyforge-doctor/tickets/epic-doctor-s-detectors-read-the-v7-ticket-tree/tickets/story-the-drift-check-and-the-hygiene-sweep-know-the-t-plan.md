---
title: '83.8: The drift check and the hygiene sweep know the ticket tree''s shapes'
type: feature
ticket: 8
created: '2026-12-16'
status: done
story: 83-8-the-drift-check-and-the-hygiene-sweep-know-the-ticket-tree-s-shapes
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py", "scripts/bmad_drift_check.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/hygiene_definitions.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_shelf.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/live_proof_surfaces.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_config.py", "scripts/docs_station_verify.py", "src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py", "src/shared/packages/pyforge-doctor/tests/unit/", "tests/scripts/", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/meta/test_package_half_is_the_oracle.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-drift-check-and-the-hygiene-sweep-know-the-t-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - .agents/skills/bmad-agent-dev/step-04-review.md
  - .agents/skills/bmad-retrospective/workflow.md
warnings:
  - >-
    Built on lane `v7-w2-doctor-h` from the wave tip `9c5ec7258a`, beside lane `v7-w2-doctor-i` (doctor 83.13 and
    83.14), whose Surface also names `sources/factory.py` (the skill path, `_skill`). This Story touches no line of
    `_skill`.
deferred:
  - summary: >-
      The guard's retired literal `sprint-status` still matches three constants this Story kept on purpose: the
      check code `hollow-sprint-status`, which other readers parse, and the Tier-3 sprint feed row in factory and
      in its reference copy, a file marshal still writes and reads in Tier 3 (ruling (ae)). Each keeps a guard row
      at count 1, so the baseline cannot reach empty at Story 83.12 unless the guard learns that a check code and a
      Tier-3 row are no retired planning path, or the feed retires.
    evidence: >-
      `src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json` holds
      `hygiene_definitions.py`, `sources/factory.py` and `scripts/bmad_drift_check.py` at `sprint-status` 1;
      marshal's `cli/adapters.py` `_materialize_smoke_scaffold` writes the feed and `cli/init.py` reads it. The lead
      session's decision (2026-12-16): these rows go to Story 83.12, since the guard exempts check codes and Tier-3 rows.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/hygiene_definitions.py:38
    severity: low
  - summary: >-
      The hygiene sweep takes about 19 s on the converted tree: the orphan class sends 134 candidates, 268 fixed
      strings, to one `git grep` over the whole repository. Advisory and correct, but slow for a detector lane.
    evidence: >-
      `python -m pyforge.doctor.sources bmad-output-hygiene` on `ad7be7e056` ran 18.9 s wall; the candidate count is
      the files of the nine initiative folders that `hygiene_definitions.py` gives no convention. The separate review of the
      Story measured 10 to 19 s, and the sweep is not on `doctor check`'s path.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py:382
    severity: low
  - summary: >-
      `classify()` reaches every initiative, but the drift check's coverage walks marshal's alone (its documented
      scope). Over the other eight, 81 files match no rule: the root companions of single-Spec initiatives
      (`contract.md`, `glossary.md` and the rest), atlas's PRD run files and steward's design-thinking prototypes.
    evidence: >-
      `sources/factory.py` `check_coverage` walks `_roots`, marshal's project and initiative folders; a scratch walk
      of all nine initiative folders through `classify` on `ad7be7e056` gave 76 `UNKNOWN` paths, none in marshal's. The separate
      review counted 81 at the final commit (herald 13, atlas 22, warden 13, mason 6, doctor 3, scribe 4, steward 20), and
      the count in this entry's summary is corrected to it. The lead session's decision (2026-12-16): the drift check's
      coverage stays marshal-only.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1553
    severity: low
  - summary: >-
      The token table the Tier-3 meta-test uses to find a row's writer is too generic, so a mutant that loosens it survives
    evidence: >-
      2026-12-12, the separate review of Story 83.8 (mutant M12b, the one survivor of 20). `_TREE_WRITER_TOKENS` in
      `test_bmad_drift_tier3_marshal_shapes.py` maps each ticket-tree row to a token that marshal's sources may carry for
      other reasons. The lead session's note of 2026-12-16 gives the tightening to Story 83.12.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py:750
    severity: low
  - summary: >-
      The speed-budget test of `doctor check` is sensitive to the load of the host
    evidence: >-
      2026-12-12, the separate review of Story 83.8. `test_check_speed_budget.py` documents its own margin as about 1.8x
      idle and 1.25x loaded (line 73); the review counted the test among the failing ids at the start and the end alike.
      No owner is named.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py:73
    severity: low
  - summary: "Marshal's `init` makes a loop home's `_bmad-output/implementation-artifacts` link, which doctor's shelf check names as a stray."
    evidence: "`cli/init.py` lines 2668 to 2687 make the link in a loop home, relative, to `projects/<slug>/implementation-artifacts`, because the released bmad-loop reads its Tier-3 folder there. `docs-shelf-occupancy` lists the names it allows at the root of `_bmad-output/` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_shelf.py` line 39) and the link's name is not one, so the check warns when it runs in a loop home. Fix: allow the name when it is a link into `projects/`, or make no link once the homes un-park on a release that needs none."
    location: "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_shelf.py:39"
    severity: low
---

<intent-contract>

## Intent


**Approach:** each reader takes its paths from the store adapter (`sources/store.py`) and the core resolver it wraps,
and knows the ticket tree's shapes by dated rules, each naming its writer. No source reaches around the adapter.

### Readings this Story makes

- **The drift check's subject stays marshal's.** The detector is scoped to marshal's factory documents (its module
  docstring); the Story moves the subject, not the scope. Its coverage walk reads marshal's initiative folder, the
  project folder beside marshal's Tier-3 folder (`.bmad-config.toml`, `.sync-baseline.json`, `README.md`,
  `SYNC-RUNBOOK.md`) and the Tier-3 folder. The classification rules are written relative to an initiative folder,
  so any of the nine initiatives, the guild's among them, classifies by the same rules.
- **The four path constants** are `PROJ_REL`, `IMPL_REL`, `_proj` and `_impl` with `_plan` (the initiative folder):
  each is derived from `store.tier3_folder` and `store.initiative_rel`.
- **Stale Dream status** reads the entries' statuses (every entry `done`, at least one) instead of the retired ledger.
- **The finding line** leads with the subject (`_finding`'s message is `<subject>: <detail>`), and a document's
  subject is its path from the repository root.
- **A plan as a writer** is cited `<station>:<epic>.<story>` (the agy-smoke row cites `marshal:136.2`) and resolved
  through core's reader, since only the store adapter spells the tree's paths.

## Boundaries & Constraints

**Always:** reach the store through `sources/store.py`; show each new or restated test red first; read every verdict
from its exit code; keep every check code other readers parse.

**Never:** edit a the initiative ticket, a memlog, a ledger, a `tickets.toml`, the conda-forge-expert test or a Dream; edit any
file under `_bmad-output/` but this plan; reach the network.

## Acceptance Criteria


## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-11 and DOCTOR-CAP-42 (each amended 2026-12-06); DOCTOR-CAP-12,
  DOCTOR-CAP-43, DOCTOR-CAP-54, DOCTOR-CAP-77 and DOCTOR-CAP-99 realized with no text change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the doctor unit tests of each moved reader; the five checks on the lane; doctor's two halves and
`tests/scripts` compared by failing test id with the start commit (`9c5ec7258a`); the conda-forge-expert integrity
test; `lint-types`; the planning-store guard; the retired-path guard; the two cross-station ratchets.

## Result

Built on `v7-w2-doctor-h` from `9c5ec7258a`.

Each Then, its test, its red log (`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-h/`):
- every file of a fixture initiative classified, no `uncovered`: `test_sources_factory.py::
  test_every_file_of_a_ticket_tree_initiative_is_classified` and `test_a_plan_s_saved_attempted_change_is_not_a_stray_file`
  (red: `red-factory-tree.log`);
- a look-alike still HARD-fails: `test_a_ticket_tree_look_alike_still_hard_fails` (3 cases; red in the same log, as a
  `FileNotFoundError`, since the start code had no initiative folder to plant in);
- a plan with no readable status is the hollow-status WARN: `test_sources_hygiene.py::
  test_a_plan_with_no_readable_status_is_the_hollow_status_warn_and_one_with_a_status_is_not` and
  `test_hygiene_definitions.py::test_is_hollow_plan_status_*` (red: `red-hygiene.log`, `red-hygiene-defs.log`);
- `program-pyforge` and `backlog` allowed, `projects` allowed, a stray still named:
  `test_sources_docs_shelf.py::test_the_planning_store_and_the_backlog_are_allowed_and_a_stray_is_still_named`
  (red: `red-docs-shelf.log`);
- a planted drift names its path in the line: `test_a_planted_drift_is_reported_with_its_path_in_the_finding_line`;
  the fourteen `pin-missing` clear: `test_the_living_documents_are_read_in_marshal_s_initiative_folder` (red:
  `red-factory-tree.log`); `bmad-drift-check` exits 0 on the tree with three WARNs that were there at the start (the
  sync baseline's two `surface-changed`, `pixi-env-matrix-stale`);
- render config: `test_sources_bmad_config.py::test_a_key_only_the_retired_user_layer_repeats_is_no_finding` (red:
  `red-bmad-config.log`); verify page: `tests/scripts/test_docs_station_verify.py` restated (red on the start script
  with only the constant's name planted: `red-docs-station-verify.log`);
- the reference copy: `tests/scripts/test_bmad_drift_check_tier3_classify.py::test_reference_ticket_tree_rows_equal_factorys`
  and `test_reference_classify_matches_factory_over_a_ticket_tree` (red: `red-script-sync.log`);
- a writer for every new row: `test_bmad_drift_tier3_marshal_shapes.py::test_every_ticket_tree_row_names_a_real_writer`;
  the scan resolves `execution_dir` (and marshal's helpers whose every return is a Tier-3 folder):
  `test_marshal_ast_scan_covers_expected_segments` (red at the start: `start-live.log`).

The And: `bmad-drift-check`, `bmad-output-hygiene-check`, `docs-shelf-occupancy-check`, `live-proof-surface-check` and
`bmad-render-config-ambiguity-check` exit 0 (`final-*.log`); `test_bmad_artifacts_integrity` exits 0
(`final-cfe-integrity.log`); the guard's baseline loses every row of these files except the three `sprint-status`
rows of the first deferral (the baseline holds 16 constants in 12 rows, from 188 in 26).

Core's exclusions ratchet passes; steward's trigger map fails the seven ids it failed at the start, and one of its
lines now names this Story's meta-test (the root handoff below).


Texts for the lead (none edited here):
- `contract.md:447`, current: `| \`bmad-drift\` | \`_bmad-output/projects/pyforge-marshal/\` (\`.sync-baseline.json\`,
  \`SYNC-RUNBOOK.md\`, the planning and Tier-3 trees it classifies); ...`; proposed: `| \`bmad-drift\` | marshal's
  initiative folder (its living documents and ticket tree, \`SYNC-RUNBOOK.md\` once it moves there), the project folder
  beside its Tier-3 folder (\`.sync-baseline.json\`, \`SYNC-RUNBOOK.md\` until then) and the Tier-3 folder it classifies;
  the capability id map (a Spec's companion folder); ...` (the rest of the row unchanged).
- `contract.md:354`, current: `| \`sources/hygiene.py\` | \`_check_hollow_sprint_status\` | ...`; proposed: the same row
  with \`_check_hollow_plan_status\`.
- `contract.md:458`, current: `\`_bmad/config.toml\`, \`_bmad/config.user.toml\`, \`_bmad/custom/config.toml\`,
  \`_bmad/custom/config.user.toml\``; proposed: `\`_bmad/config.toml\`, \`_bmad/custom/config.toml\`,
  \`_bmad/custom/config.user.toml\` (the layers BMAD v7 merges)`.
- `contract.md:463`: add after "the \`_bmad-output/\` root": "(the planning store, \`backlog\` and \`projects\` allowed)".
- `contract.md:469`, current: `this Spec folder's \`live-proof-surfaces.md\``; proposed: `the \`live-proof-surfaces.md\`
  beside doctor's initiative ticket`.
- `initiative-pyforge-doctor.md`, DOCTOR-CAP-11 and DOCTOR-CAP-42: each `(unbuilt; Story 83.8)` reads `(built; Story
  83.8)`; DOCTOR-CAP-42's Success `running the sweep against all 8 projects` reads `running the sweep against the nine
  initiatives`.
- Root handoff for `ROOT_HANDOFF_INPUTS` (steward's trigger map): `src/shared/packages/pyforge-doctor/tests/meta/
  test_bmad_drift_tier3_marshal_shapes.py` hands the repository root to `pyforge.core.ticket_tree.read_statuses` (it
  reads marshal's initiative ticket tree to resolve the `marshal:136.2` writer).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `a8aeb5f258a5063ec`, lane `v7-w2-doctor-h`,
`9c5ec7258a..c52271d62d`), passed the Story with five deferrals and no send-back, so `review_loop_iteration` is 1.

Measures, as the reviewer took them. The classification is right on planted shapes and look-alikes (on the real tree 3 planted
look-alikes read as 3 `uncovered`, a fail at exit 2; the look-alike test is red for the right reason on 3 loosening mutants);
the hollow-status WARN and the shelf-root allowances are right; the 14 `pin-missing` findings clear (16 documents; the M7
mutant is killed); `bmad-drift-check`, `docs-shelf-occupancy-check`, `live-proof-surface-check`,
`bmad-render-config-ambiguity-check` and `bmad-output-hygiene-check` exit 0; the retired-path baseline falls from 26 rows and
188 constants to 12 and 16; the oracle's gap ceiling 22 to 19 is true (the M17 mutant is killed); no second resolver (15 of
15). The hygiene sweep takes 10 to 18 s and is not on `doctor check`'s path. Suites: the doctor failing ids fall from 101 to 93
with none new (the speed budget is load noise) and the 9 repaired are as claimed; `tests/scripts` 3 = 3; scripts-lib 12 = 12;
the core ratchet passes (18); the steward trigger map is 7 = 7, with one line naming `test_bmad_drift_tier3_marshal_shapes.py`
(the undeclared root handoff the builder listed); `lint-types` 0. Of 20 mutants 19 were killed and M12b survives (the first
added entry). The texts (contract lines 447, 448, 354, 458, 463 and 469) are true. `test_public_contract` is red because the
contract moved, and is Story 83.12's.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Drift coverage stays marshal-only; the plan's third entry holds the count, corrected here from 76 to 81 files.
2. The three `sprint-status` rows the guard still holds go to Story 83.12, since the guard exempts check codes and Tier-3 rows.
3. Both `SYNC-RUNBOOK.md` classification rows stay until the store patch of marshal Story 139.15 lands; it has (the runbook is in
   marshal's initiative folder at this close), and the rows are still in `factory.py`.
4. The generated station-verify page and the task description at `pixi.toml` line 1508 are regenerated at the wave close; the
   review's `_TREE_WRITER_TOKENS` tightening goes to Story 83.12; marshal's `init` links (`cli/init.py` lines 847 and 2908) go to
   marshal; the root handoff of `test_bmad_drift_tier3_marshal_shapes.py` is the integration change's.
5. The contract's six rows and the status tags are rendered at this close, by the decision line on the Spec's memlog: contract
   lines 447, 448, 354, 458, 463 and 469 take the builder's texts as the review found them true (line 447 also takes the skill
   path `.agents/skills/` of doctor Story 83.14's text); the tags of DOCTOR-CAP-11, DOCTOR-CAP-42 and DOCTOR-CAP-93 read built,
   and the Success of DOCTOR-CAP-42 reads 'against the nine initiatives'. Line 447 says `SYNC-RUNBOOK.md` "once it moves" and
   "until then", which the move of marshal Story 139.15 has since made past; the lead session's text pass reads it again.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-h`, 17 picks, `9d62c11a2e` (the plan, ready for dev) to
`4cb133f4d0` (the plan in review).

Stays open: seven deferral entries (all low); the lead session's regeneration of the station-verify page at the wave close. No
operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session.
- 2026-12-16: in-progress.
- 2026-12-16: moved to in-review by the build session; three findings recorded under `deferred:`.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1).
  The count of files no rule matches is corrected from 76 to 81, four entries are added, and the Result's last part holds the
  review, the lead session's decisions and what stays open.

</intent-contract>
