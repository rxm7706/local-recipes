---
title: '165.2: prove-landed and estate realize judge a v7 tree, and a parked loop home is neither passed nor failed'
type: chore
ticket: 2
created: '2026-12-12'
status: done
story: 165-2-prove-landed-and-estate-realize-judge-a-v7-tree-and-a-parked-loop-home-is-neither-passed-nor-failed
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate_realize.py", "docs/governance/realization-register.yaml", "docs/how-to/refresh-the-estate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/release-cadence.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-the-upgrade-duty-moves-bmad-by-pinned-refs-its-p-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-spin-refuses-by-name-and-the-loop-homes-plan.md
  - scripts/skill_lock_check.py
  - scripts/bmad_override_check.py
  - docs/governance/bmad-module-set.toml
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred:
  - summary: >-
      The realization register's bmad-method row still lists the 6.x checks bmad-drift-check and bmad-estate-check as
      its tests, which estate verify runs for the row.
    evidence: |-
      Read 2026-12-12 at build: docs/governance/realization-register.yaml lines 32-33 list both; estate_verify.py:762
      reads the row's test list. This Story moved the row's steps and probe to v7 and left its test list: what v7 check
      replaces bmad-drift-check there (the lock check, the override check) is a register decision beyond the Surface.
    location: docs/governance/realization-register.yaml:32
    severity: medium
  - summary: >-
      The register's bmad-method step is the add form at the module set's own ref, which refuses as a zero-diff apply
      (trap 12) when the conda package moved but the module set did not.
    evidence: |-
      upgrade.py:1617 refuses an apply whose installs changed nothing beside the module set; the register's step
      (realization-register.yaml:18) passes the ref the module set already holds. Whether realize should run
      `--apply --restore` instead, or skip when the ref did not move, is the lead's decision.
      2026-12-12, the lead session's decision on the separate review of Story 165.2: realize keeps the add form at the
      module set's ref (the Story's Then); this deferral stays, at medium.
    location: docs/governance/realization-register.yaml:18
    severity: medium
  - summary: >-
      The station trigger map's `ROOT_HANDOFF_INPUTS` does not declare `test_upgrade_prove_landed_v7_tree.py`, a test
      that hands the repository root to the code under test.
    evidence: |-
      2026-12-12, the separate review of Story 165.2, D1, medium: the declaration for `steward_live` lacks
      `tests/unit/test_upgrade_prove_landed_v7_tree.py`, so the trigger map's meta-test names one extra handoff, this
      Story's. Owner: the wave 2 integration change (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1937
    severity: medium
  - summary: >-
      The help text of `steward upgrade prove-landed` and `steward upgrade verify` still names the drift integrity check
      and the CFE meta-tests, which the gate no longer runs.
    evidence: |-
      2026-12-12, the separate review of Story 165.2, D3, low: `cli.py:1756-1758` (the verb's help) and `:1765` and
      `:1799` (the `--repo-root` help of the two verbs, 'drift + CFE gates') were left; `cli.py` is not on this Story's
      Surface. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py:1756
    severity: low
  - summary: >-
      A `bmod.toml` that is not valid TOML raises out of the realize probe.
    evidence: |-
      2026-12-12, the separate review of Story 165.2, D4, low: the probe's `tomllib.loads` of `bmod.toml` is not
      caught, so a file that does not parse raises out of the probe. The review gave the line as `:158`; it is `:159`
      on the wave's branch. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate_realize.py:159
    severity: low
  - summary: >-
      `steward estate plan` can make up to ten GitHub requests of 5 seconds each, and a DNS wait is not covered by
      that timeout.
    evidence: |-
      2026-12-12, the separate review of Story 165.2, D5, low: the plan's BMAD table asks `suite.fetch_github_latest`
      once for each BMAD package (`estate.py:940-948`; the timeout is `suite.py:51`). It is fail-open; the review's
      note is that the 5 seconds do not cover a DNS wait. Owner: steward (the review's word; no Story is named).
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate.py:948
    severity: low
  - summary: >-
      This plan's Result says three commits where the lane has four before the fixes, and names no Story for the
      97 failing ids of steward's live half.
    evidence: |-
      2026-12-12, the separate review of Story 165.2, D6, low (plan text; the zero-diff refusal it also names is the
      third entry above). The Result says "in three commits after the plan's opening" and omits `c792122dd3` on the
      lane (`0dc1ffb488` on the wave's branch), the commit that keeps the fetch's environment and tests the swap's link
      refusal. The 97 failing ids of the live half are the same at both ends; the one this Story's fixes name,
      `test_catalog_argv_cited_in_tracked_install_matrix`, reads the v6 path of `install-matrix.md`, and the lead
      session's decision of 2026-12-12 gives it to the wave 2 integration change (the re-point after the fold). Owner:
      steward (the review's word; no Story is named for the rest).
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-prove-landed-and-estate-realize-judge-a-v7-tree-plan.md:203
    severity: low
---

# 165.2: prove-landed and estate realize judge a v7 tree, and a parked loop home is neither passed nor failed

## Intent

`steward upgrade prove-landed` (STEWRD-CAP-13) judges the v7 tree, and `steward estate realize` and `steward estate plan`
(STEWRD-CAP-167) read the lock and the module set. Before this Story the gate ran `bmad-drift-check` and the conda-forge-expert
skill's `test_bmad_artifacts_in_sync`, both readers of the 6.x factory documents, then refreshed and asked marshal of
each loop home; realize targeted the bare conda version of `bmad-method`, which names no upstream tag; and the plan's
BMAD table read `_bmad/_config/manifest.yaml`, which v7 does not write.

## Readings

1. **The gate's rows, in order.** `skill-lock-check` (the whole check of `scripts/skill_lock_check.py`, loaded from
   the tree as the apply loads it; a finding, or a check that cannot judge, fails it), `bmad-override-check`
   (`scripts/bmad_override_check.py` run with this interpreter; exit 0 passes, 1 fails with its `FINDING` lines, any
   other exit fails as "could not run (exit N)"), `ticket-store` (`tickets.py status` through `pyforge.core.ticket_tree`,
   for the program and for each of `planning_store.initiatives()`), then each loop home. The drift check's integrity
   and the CFE meta-tests leave the gate: both read the 6.x factory documents. `_run_bmad_drift_task` stays, since the
   session check uses it.
2. **Each initiative, not the program alone.** The Story names "the program's `tickets.py status`". The program's
   status counts each initiative but does not carry an initiative's `problems` (a plan for no ticket, a status no
   ticket takes): a plan planted in the steward initiative is invisible to it. So the row asks each initiative too,
   and names the folder of each problem. Read on this tree: `order_conflict` entries are not counted, as
   `bmad_v7_verify.py` does not count them.
3. **The override check's exit 2.** On this tree it exits 2 (`_bmad/render/.gitignore` is missing until
   `bmad-setup` runs). A check that cannot judge gives no verdict, and no verdict is never a pass, so the row fails
   with the check's own message and its remedy. The real gate on this provisional tree therefore reads FAIL on that
   row until setup runs; the fixture tests prove the row passes on a tree where setup ran.
4. **Parked.** `marshal homes --format json` gives each home `home_state` and `home_state_reason` (marshal Story
   139.7). A home whose state is `parked` is neither refreshed nor asked; its gate line is `[parked]`; the report
   counts it (`homes_parked`, and `0/0 clean, 8 parked` in the headline); the verdict passes when every other row
   passes, so a parked home is never counted as passed and never as failed. A desynced home still fails, parked or
   not. A home in a state the gate does not read fails, naming the state. A home with no `home_state` is judged as
   before.
5. **The plan's BMAD table.** Columns: pinned (the `pixi.toml` floor), installed (for `bmad-method`, `[bmod] version`
   of `.agents/skills/bmod-core-tools/bmod.toml`, else the lock's BMAD-METHOD ref without its `v`: Story 165.3's
   reading), locked (the ref `skills-lock.json` holds the package's skills at, for the module-set source whose
   repository is named for the package; `n/a` outside the lock, `mixed` on two refs) and latest (that source's latest
   release through `suite.fetch_github_latest`, fail-open). The production plan never wired a latest reader before
   (`bmad_latest` stayed at its default, `lambda _pkg: None`), and steward may not import doctor (STEWRD-CAP-182).
   `estate.py` stays line-neutral up to `class EstateDuty` (line 748), so the compiled skill's AST anchors (46, 439,
   603, 720, 748) still land; the new readers sit at the end of the file.
6. **Realize.** The register's `bmad-method` step takes `{module_set_ref}` (the module set's one ref for
   BMAD-METHOD, from `upgrade.read_module_set`), and so does the report-only pre-flight; a module set that pins no one
   ref fails the row and the pre-flight records why. `{locked}` stays for any other row. The probe reads
   `bmod.toml` (`bmod.version`), so the file probe reads TOML beside YAML. Realize prints a BMAD line, read from the
   lock and the module set, and returns ok as before.

**Lead amendments of 2026-12-12, built to:** (a) the Surface gains the release-cadence runbook, steps 2 to 4: the
patch for its steps 2 to 5 goes to the lead (this lane commits nothing under `_bmad-output/` but this plan); (b) the
register's bmad-method realize step names the v7 upgrade form (no `--package-root`), `estate_realize.py` passes the
module set's ref for BMAD-METHOD (`docs/governance/bmad-module-set.toml`, Story 164.1), never the bare conda version,
and the runbook's steps 2 to 4 give the v7 commands.

## Boundaries & Constraints

- Epic 165's rules and the converted-tree rules: no network step in any test, no real apply, no installer, no edit of
  a `SPEC.md`, memlog, ledger or `tickets.toml`. `contract.md`, `release-cadence.md` and `oracle-map.md` live under
  `_bmad-output/`: their edits go to the lead as patches proven with `git apply --check` on the lane.
- No real loop home is read, listed or written. The unit tests use fake listers and runners; the CLI tests set
  `BMAD_LOOP_HOME_ROOT` to a folder under `tmp_path` and replace `_run_marshal_command`, so no `marshal` and no
  `bmad-loop` runs; the live module builds its eight homes under `tmp_path` and its fake marshal fails the test if the
  gate asks it anything but `marshal homes`.
- `steward estate realize --yes` stays the operator's, and the session hook's denial of it stays. The real
  `estate realize` was not run: without `--yes` it still runs every due row that has no operator gate, among them
  bmad-loop's `marshal refresh` in each folder under the real loop-home root.
- The duty count does not move and no verb or flag is added; `cli.py` is untouched.

## Acceptance Criteria

1. On a fixture v7 estate with eight fixture homes marshal reports parked, `steward upgrade prove-landed --no-init`
   exits 0, its three tree rows are `[ok]`, each home is `[parked]`, the headline reads `0/0 clean, 8 parked` and the
   notes say `loop homes parked: 8 of 8` (`test_upgrade_prove_landed_v7_tree.py::test_the_gate_exits_0_on_a_v7_tree_with_every_home_parked_and_says_how_many`).
2. It exits non-zero, naming the row, on a planted lock mismatch, a planted halting render and a planted store problem
   in one initiative; an override check that cannot run, and a `tickets.toml` that cannot be read, each fail their row
   (`test_upgrade_prove_landed_v7_tree.py`).
3. With `--no-init` it writes nothing in a loop home, judged or parked: fixture homes compared byte for byte
   (`test_upgrade_prove_landed.py::test_no_init_writes_nothing_in_a_loop_home[homes-judged|homes-parked]`); without it
   the relay refresh writes in a judged home and never in a parked one.
4. A parked home is never counted as passed: beside a clean home the verdict passes with `1/1 clean, 1 parked`, beside
   a failed one it fails; a desynced home fails even when parked; a state the gate does not read fails by name; the
   real gate runs nothing in a parked home (`test_upgrade_prove_landed.py`).
5. `steward estate realize` without `--yes` prints the BMAD row from the lock and the module set, skips the
   operator-gated apply and returns ok (`test_estate_realize.py::test_realize_without_yes_prints_the_bmad_row_from_the_lock_and_the_module_set`).
6. The register's bmad-method step and the pre-flight target the module set's ref, never the conda version; a module
   set with no one ref fails the row; the probe reads `bmod.toml` (`test_estate_realize.py`).
7. The plan's BMAD table shows the pin, the locked skills' ref and upstream's latest; installed is the core record,
   else the lock's ref, never the 6.x manifest; the production plan asks upstream for the source the module set names
   (`test_estate.py`).
8. Both halves of steward's suite: no test id fails at the end that passed at the start; lint-types exits 0;
   `test_skf_steward_skill.py` passes 8; the resolver guard passes; the duty-count tests hold.

## Binding

- spec-pyforge-steward STEWRD-CAP-196 (FR-70); amends STEWRD-CAP-13 and STEWRD-CAP-167 (the sentences go to the lead).

## Verification

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, against the failing ids
  of the start commit `c8f631e79e`.
- `pixi run --frozen -e pyforge-guild lint-types`; the resolver guard
  (`pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`).
- The operator's one command for the real gate, after `pixi run -e pyforge-guild bmad-setup`:
  `pixi run -e pyforge-guild pyforge steward upgrade prove-landed --no-init`.

## Result

Built on `v7-w2-steward-e` in three commits after the plan's opening: `ae9a0e7f11` (the gate), `223d7c2000` (the
estate plan, realize and the register) and `5c1fe743da` (steward's live-tree job fires on the override check).

What the gate judges now, in order: `skill-lock-check`, `bmad-override-check`, `ticket-store`, then each loop home
`marshal homes` lists. A parked home's line reads `- [parked] loop-home:<slug>: parked: marshal homes reports this
home parked — not refreshed, and marshal preflight not asked; neither passed nor failed`; the headline counts it
(`homes:    0/0 clean, 8 parked`), a note gives `loop homes parked: N of M, by marshal homes' home_state; neither
passed nor failed, and nothing ran in them (marshal: <reason>)`, and `--json` carries `homes_parked`.

The three tree rows, run on this lane's own tree (loop homes not listed, `tickets.py` under this interpreter):
`[ok] skill-lock-check`, `[FAIL] bmad-override-check: could not run (exit 2): … _bmad/render/.gitignore is missing:
run pixi run -e pyforge-guild bmad-setup first …`, `[ok] ticket-store: … the program and its 9 initiatives`. So the
real gate fails on this provisional tree until setup runs (Reading 3).

Red first, each log under the build's scratch folder:

- On the start commit's `upgrade.py`, `estate.py` and `estate_realize.py` (a copy whose `repo_root()` points at the
  lane): every new or restated test of `test_upgrade_prove_landed.py` (27), `test_upgrade_prove_landed_v7_tree.py` (6
  of 7; the seventh only reads the fixture), `test_estate.py` (4) and `test_estate_realize.py` (4 new, and 5 existing
  ones crash reading the new register's TOML probe as YAML) fail.
- Eighteen mutants of the new code on scratch copies, each turning its test red: the parked state read as an ordinary
  home; a parked gate built `ok=True`; a verdict that counts a parked home as failed; `--no-init` ignored (the
  byte-for-byte home comparison goes red); an unread state judged; the tally without parked; `home_state` dropped from
  the listing; the store row asking the program only; the override row passing exit 2; lock findings ignored; override
  findings passed; store problems ignored; the pre-flight targeting the conda version; `{module_set_ref}` given the
  conda version; realize's BMAD line dropped; its lock ref replaced; the plan's latest column ignoring the reader; the
  production reader unwired.

Final evidence at `5c1fe743da`:

- Steward's suite, four segments as CI runs them: package half 1 failed / 2753 passed (start: 1 / 2740), its
  concurrency file 33 passed (start: 1 failed, a wall-clock test at 2.27 s against 2.0 s, red again when rerun
  alone), live-tree half 48 failed and 49 errors / 2053 passed (start: the same 48 and 49 / 2037), live2 74 passed.
  Compared id for id with the start: no id is red at the end that was green at the start; the one id green now and
  red at the start is that wall-clock test, which this Story did not touch.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `test_skf_steward_skill.py`: 8 passed. The resolver guard: 15 passed, run with the `pyforge-guild` interpreter
  (`pyforge-ci` is not installed on the lane, and installing it was not done).
- The trigger map: with the module tracked it named `scripts/bmad_override_check.py` as a read firing no job; with
  the path in `steward_live`'s list, its unfired reads are the start's seven, none steward's.
- `estate.py`'s AST anchors land on `class EstateDeps` (46), `def run_plan` (439), `def run_refresh` (603),
  `def run_status` (720) and `class EstateDuty` (748); `cli.py` is unchanged.

Outside the Surface, and why: `session.py` (its docstring cited the removed `run_bmad_drift_integrity`);
`test_loop_home_root_follows_the_resolver.py` and `test_upgrade_native_path_spot_checks.py` (they passed the removed
`drift_runner` and `cfe_runner`); `test_upgrade_prove_landed_v7_tree.py` (new: the real checks read files outside the
package, so the module is `live_tree`, and the package half must read nothing outside it); `test_estate.py` (its
fixture wrote the 6.x manifest the table no longer reads); `docs/how-to/upgrade-bmad-core.md` (its step 4 described
the three 6.x gates); `.github/workflows/pyforge-station-tests.yml` (the trigger map's rule above).

### Fix before landing, 2026-12-12

The review passed; the lead (2026-12-12, its own decision, not the operator's words) ordered two fixes before landing,
each test first and red. A fix session made them in two commits and nothing else; the status stays `in-review`. Logs
are in `/tmp/claude-1000/s/559319152636/scratchpad/lane-steward-e-fix/`.

1. A bare `estate realize` no longer refreshes real loop homes (`04a475dc1c`). The bmad-loop row's `realize:` carries
   `operator_gate: true` (`docs/governance/realization-register.yaml:250`), so without `--yes` the row is
   `skipped-operator-gate` and `marshal refresh --project <folder>` is not run in any folder; with `--yes` it runs
   as before (`test_realize_argv_per_moved_class`). Test: `test_a_bare_realize_never_refreshes_a_real_loop_home` in
   `test_estate_realize.py` (a bmad-loop move, two fake home folders under a tmp root, no `marshal`/`refresh` call,
   `skipped-operator-gate` in the journal). Red without the line (`fix1-red.log`: two refresh calls, 1 failed / 2
   passed), green with it (`fix1-green.log`: 35 passed). `tests/scripts/test_realization_register_check.py`: 5 passed
   (`fix1-register-check.log`); `test_estate_realize`, `test_estate_verify`, `test_estate`, `test_machine` and
   `test_machine_readiness_data`: 367 passed (`fix1-related.log`). No docs page states that a bare realize refreshes
   loop homes; `docs/how-to/refresh-the-estate.md:86` says `operator_gate: true` is for a row that "rewrites
   installer-owned files", which now also covers a row that writes in the loop homes outside this checkout, and was
   left as written. This closes the second `deferred:` entry above (the `estate_realize.py:335` one).
2. `run_override_check` runs its child through `pyforge.core.process` with a timeout (`3c96f0cc13`). It takes
   `process: ProcessPort | None` (was `runner: ToolRunner`; nothing passed `runner`), runs
   `PosixProcess().run(argv, cwd=repo, timeout_s=300.0)` and turns a `ProcessError` into the row's `could not run: …`,
   which names the timeout (`command timed out after 300.0s: …`). The 300 s is steward's own repository-script
   timeout (`preflight_ci._SCRIPT_TIMEOUT_S`): the check validates and renders each override in a child of its own, and
   the 60 s of the spot checks (`upgrade.py`) and the drift check (`session.py`) would fail a slow machine's gate for
   no reason. `default_tool_runner` and its other callers are unchanged. Tests, in `test_upgrade_prove_landed.py`:
   `test_a_hung_override_check_fails_its_row_naming_the_timeout` (an injected process that hangs unless it is given a
   timeout, and times out when it is) and
   `test_the_override_check_child_is_launched_through_core_process_never_the_raw_runner` (a real child; the raw runner
   fails the test if it is called). Red on the untouched source (`fix2-red.log`: the first a `TypeError` for the new
   keyword, the second the named failure that the raw runner was used; 2 failed), green with the change
   (`fix2-green.log`: 147 passed, 1 failed, the failure the known one below). Every existing override-row test in
   `test_upgrade_prove_landed_v7_tree.py` and `test_upgrade_apply.py` stays green.

Checks on the final commit: the Story's eight steward test files, 208 passed and 1 failed
(`story-files-final.log`): `test_catalog_argv_cited_in_tracked_install_matrix`, red at the start too (it reads the
v6 path `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/install-matrix.md`, which
the conversion moved; a reader Story repairs it). `lint-types` exit 0 (`lint-types.log`). The core ratchet
`test_station_exclusions_only_shrink.py` (run with the guild interpreter, the lane has no `pyforge-core` env):
17 passed, 1 failed, and the one line names `skill_tree.py::SkillWriteRefused` (164.7's, fixed on the wave tip), no
file of this Story (`ratchet-exclusions.log`). The trigger-map ratchet names no file of these fixes (the package half
`[steward]` passes); its one steward line is the review's D1, `test_upgrade_prove_landed_v7_tree.py` missing from
`ROOT_HANDOFF_INPUTS`, the lead's integration change (`ratchet-trigger-map.log`).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review passed this Story, so `review_loop_iteration` is 1. Two fixes the review's findings called for were
made before landing; the lead session accepted them by its own mechanical check, with no re-review.

The review, on the lane's head `df10823aeb`, as the reviewer measured it: 76 mutants, 61 killed and 15 survived, all
classified, one of them a real survivor on a clause (E01, `estate.py:350`: `bmod.toml` taking precedence over the
lock's ref, the fixture values being equal). The gate's probes were correct: the rows run in order (lock, override,
store, homes); each check that cannot judge is a named FAIL; a parked home is never passed; a parked home that is also
desynced FAILS; with all eight homes parked the gate exits 0 and nothing is refreshed. No test touches the network (a
socket-refusing plugin). Suites compared id for id showed no new red (package half the one known id, live half the
same 97); `lint-types` exit 0; the store guard passed (15). Ratchets: core's exclusions test named only Story 164.7's
`SkillWriteRefused` (fixed on the wave's branch since), and the trigger map named one extra handoff, this Story's (D1).

The lead session's earlier condition, item 6, the reviewer found true and pre-existing: a bare `estate realize` ran
`marshal refresh --project <folder>` for every real loop home (`estate_realize.py:335`, `:518-520`; the register row
`per_loop_home: true` had no `operator_gate`), and `marshal refresh` on a parked home still fast-forwards and pushes
`loop/<slug>` and syncs the Tier-3 feed (`marshal/cli/refresh.py:146-150`). The reviewer named the smallest gate,
`operator_gate: true` under the bmad-loop row's `realize:`; its pin test was red without it and green with it, and 372
related tests passed with it. The review's D2 (medium-low) was that `run_override_check` launched its child through
`default_tool_runner`, a raw `subprocess.run` with no timeout, so a hung override check would hang the gate.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. Item 6 and D2 were fixed before landing, not deferred: a gate on a write in a real home, and a hang, are not
   deferrable. The fixes are in the plan's section above (lane commits `04a475dc1c` and `3c96f0cc13`; the plan record is `20c8b874f4`).
   The lead session accepted them by its mechanical check, with no third review: the pin test is red without
   `operator_gate: true` (exit 1) and green with it (exit 0), in the lane; the override child runs through
   `PosixProcess().run(..., timeout_s=300.0)`, steward's own script timeout, which the lead session accepted.
2. The builder's five questions were answered: an override check that cannot run (exit 2) keeps its row FAIL until
   `bmad-setup` has run, since no verdict is not a pass; the store row asks each initiative as well as the program;
   upstream's latest comes through steward's own fail-open `suite.fetch_github_latest`, and the review found no test
   makes a call; realize keeps the add form at the module set's ref, and its zero-diff deferral stays, now at medium;
   bmad-loop's realize row takes `operator_gate: true`.
3. D1 is the wave 2 integration change's. D3 to D6 are low deferrals of this plan. D6's one named red,
   `test_catalog_argv_cited_in_tracked_install_matrix`, red at both ends, is the integration change's (it reads the v6
   `install-matrix.md` path).
4. The review's seven corrections to the builder's patches were applied at this close where they touch a file this
   close writes: the parked home that is also desynced fails (the contract's prove-landed row, the runbook's step 5
   and the memlog); the `estate plan` contract row says what `n/a`, `unknown` and `mixed` mean in the locked column
   and that the installed column strips a leading `v` for `bmad-method` only; the surface reconcile names
   `tests/unit/test_upgrade_preflight.py`; the memlog no longer says STEWRD-CAP-196's prove-landed and realize clauses are
   built without the zero-diff exception; the runbook says the gate itself runs `bmad-loop init`. The two corrections
   to capability text (STEWRD-CAP-13's success holds on a tree where `bmad-setup` has run; STEWRD-CAP-167's table) are left for the
   lead session with the builder's sentences, which are not rendered here.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-e`, 9 commits, `52710a02ad` (the plan, in progress) to
`04fc33a545` (the plan, with the two fixes). The lead session found three files that differ from the lane only by
other landed Stories (every line the lane added is present), and 7 related test files passed (211).

Stays open: seven deferrals in this plan, three medium (the register's test list; the zero-diff refusal; the trigger
map's handoff, the integration change's) and four low. The real gate waits on the operator: after `bmad-setup`, run
`pixi run -e pyforge-guild pyforge steward upgrade prove-landed --no-init`; until setup has run its override row reads
FAIL ("could not run"). The builder's sentences for STEWRD-CAP-13 and STEWRD-CAP-167 are left for the lead session's spec-text pass.

## Spec Change Log

- 2026-12-12: STEWRD-CAP-13 and STEWRD-CAP-167 sentences, the contract rows, the oracle-map rows, the runbook's steps 2 to 5 and
  the memlog line handed to the lead as text and patches; none is applied on this lane.
- 2026-12-12: closed `done` by the lead session after the separate review and two fixes before landing. The contract
  rows, the oracle-map rows, the runbook's steps 2 to 5 and the memlog lines are applied at the close, with the
  review's corrections; the sentences of STEWRD-CAP-13 and STEWRD-CAP-167 stay with the lead session (see "Reviews and `done`" in
  Result).

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-69` (FR-70). Restored on the evidence of `archive-v6/epics.md` line 11996, the archived Story 165.2's `**FR/AD:**` field: spec-pyforge-steward CAP-196; FR-70; amends spec-pyforge-steward CAP-13 and CAP-167 (its BMAD table), rendered by this Story; no AD moves
