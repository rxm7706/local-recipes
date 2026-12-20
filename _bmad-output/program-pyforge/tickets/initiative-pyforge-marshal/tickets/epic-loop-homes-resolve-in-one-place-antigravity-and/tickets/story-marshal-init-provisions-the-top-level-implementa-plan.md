---
title: '136.8: marshal init provisions the top-level implementation-artifacts link'
type: bugfix
ticket: 8
created: '2026-12-06'
status: done
story: 136-8-marshal-init-provisions-the-top-level-implementation-artifacts-link
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_init.py'
  - 'src/shared/packages/pyforge-marshal/tests/**'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/deferred-work-ledger.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-8-marshal-init-provisions-the-top-level-implementation-artifacts-link.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - docs/dreams/pyforge-marshal.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/scope.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A home that `marshal init` provisions cannot run a loop. `init` writes the nested Tier-3 backlink (`_bmad-output/projects/<slug>/implementation-artifacts`), the `_bmad-output/planning-artifacts` link and the marker, and never the top-level `_bmad-output/implementation-artifacts` link (`cli/init.py:25-27` scopes it out; marshal's ledger holds it as `DW-1-5-12`). The installed `_bmad/bmm/config.yaml` resolves `implementation_artifacts` to that top-level path. On 2026-12-06, in each of the eight loop homes, `bmad_loop.bmadconfig.load_paths` names a sprint status under that path and the file does not exist: marshal's own story-feed check (`HarnessPort.story_feed_error`, `adapters/harness_bmadloop.py:1680`) fails, `bmad-loop validate` reports "sprint status file not found", and steward's `prove-landed` reads red (`DW-steward-100-9`). `verify_scope` (`scope.py`) already treats the marker and both top-level links as one triangle. The mitigation `DW-1-5-12` names, running `bmad-switch` in the home, is denied to an agent session by the session hook.

**Approach:** `marshal init <slug>` also makes `_bmad-output/implementation-artifacts` a relative link to `projects/<slug>/implementation-artifacts`, through marshal's own file port, after the nested backlink exists and by the same reconcile-then-act rule as the `planning-artifacts` link: read the real state, write only what differs. A link that names another project is scope drift, reported as today and not repointed. A real directory at that path may hold Tier-3 state that a consumer wrote there (the hazard `DW-1-5-12` describes): `init` never deletes or replaces it; it refuses, names the path and exits non-zero.

Ledger key: `136-8-marshal-init-provisions-the-top-level-implementation-artifacts-link`. Type / Effort / Deps: fix / S / none. Flag: none (a fix: it restores the single path the capability promises).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-58 (concurrent loop homes with single-sourced Tier-3 state), realized with no text change; AD-11 and AD-21 hold; no AD moves.

## Boundaries & Constraints

**Always:**
- Make every write through marshal's `FsPort`/`VcsPort`, so the write-boundary meta-test sees it.
- Keep the link relative (`projects/<slug>/implementation-artifacts`), the form `verify_scope` reads and the form of the `planning-artifacts` link.
- Check real state before any write: a converged home sees zero writes and exit 0.
- Write each new test first and show it red against `init` before the fix.
- Move the station contract and its meta-tests in the same change if `init`'s text or JSON output gains or renames anything.

**Never:**
- Never delete, move or replace a real file or directory at `_bmad-output/implementation-artifacts`.
- Never repoint a link that names another project: that is scope drift. Before this story `init` refused it only where its desync guard fired: two recognized corners of the marker and the two top-level links disagreeing, or the marker and the `planning-artifacts` link agreeing on another project. In a home that guard let through, `init` left such an `implementation-artifacts` link where it was and went on to write the other corners, and in a home with no marker it repointed such a `planning-artifacts` link. Since this story `init` refuses either link with `MRS-INIT-003` in every home, whatever the marker says (the operator's ruling of 2026-12-06 for the `planning-artifacts` link, "Refuse both").
- Never change the nested backlink step, the marker step, `verify_scope`, or any other verb.
- Never run `marshal init`, `bmad-switch`, `bmad-loop init` or any other command against a real loop home under `~/.bmad-loops/` from an agent session: the operator runs `marshal init` for each home.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `marshal init` writes a home's nested Tier-3 backlink, its `planning-artifacts` link and its marker, and never the top-level `_bmad-output/implementation-artifacts` link (`DW-1-5-12`); the installed `_bmad/bmm/config.yaml` resolves `implementation_artifacts` to that top-level path; so on 2026-12-06 `bmad_loop.bmadconfig.load_paths` names a sprint status that does not exist in each of the eight loop homes, `bmad-loop validate` reports it as a problem, and steward's `prove-landed` reads red; and the operator ruled the fix on 2026-12-06
**When** `marshal init <slug>` also makes `_bmad-output/implementation-artifacts` a relative link to `projects/<slug>/implementation-artifacts`, through marshal's own file port, after the nested backlink exists
**Then** a home `marshal init` provisions resolves its story feed, and `verify_scope` reads the marker and both links as agreeing; a re-run on a converged home writes nothing and exits 0; a link that names another project is reported as scope drift and not repointed, as today; and a real directory at that path is never deleted or replaced: `init` refuses, names it and exits non-zero
**And** no other step of `init` changes; every write goes through marshal's ports; the station contract and its meta-tests move with any change to `init`'s output; `DW-1-5-12` is closed with file:line evidence; both marshal suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass; and after the operator runs `marshal init` for each of the eight homes, each home's story feed resolves

- **AC1 — The new tests of `marshal init` pass.** Expected: exit 0; each new test fails against `init` before the fix (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_init.py -q -p no:cacheprovider -k "top_level_implementation"
  ```

- **AC2 — Both marshal suites pass.** Expected: both exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -p no:cacheprovider -n auto
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta -q -p no:cacheprovider -n auto
  ```

- **AC3 — After the operator's `marshal init` runs, every loop home resolves its story feed.** Expected: exit 0 after those runs; exit 1 before them, naming all eight.

  ```bash
  .pixi/envs/pyforge-guild/bin/python -c "import sys,os
  from pathlib import Path
  from bmad_loop import bmadconfig, sprintstatus
  root=Path(os.environ.get('BMAD_LOOP_HOME_ROOT') or Path.home()/'.bmad-loops'); bad=[]
  homes=sorted(h for h in root.iterdir() if (h/'_bmad').is_dir())
  for h in homes:
      try: sprintstatus.load(bmadconfig.load_paths(h).sprint_status)
      except Exception as e: bad.append(h.name)
  print(len(homes),bad); sys.exit(0 if homes and not bad else 1)"
  ```

  Hand-off for the operator's eight runs: they need this branch's `marshal init`. Until the change is merged, run each from the root of this branch's worktree (`pixi run --frozen -e pyforge-guild marshal init <slug>`), not from the main checkout, whose `init` does not write the link. Each run should print `symlink: done`. This command exiting 0 afterwards proves the eight runs.

- **AC4 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC5 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC6 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-58, realized with no text change; MARSHL-CAP-1, amended in its success line (it names both top-level links and the refusals); AD-11 and AD-21 hold; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the dated entry of 2026-12-06 (a home `marshal init` provisions resolves its story feed).
- Rulings: the operator's answers of 2026-12-06: asked whether the bmad-loop orchestrator still runs on loop homes before the move to BMAD v7, "Yes, fix gate now"; and, asked how many of the five deferrals to solve, "Solve all five here". The question named steward's gate; the session reported before the work began that the gate is right and that the fix belongs in `marshal init`.
- Epic: Epic 136 (in progress).
- Ledger key: `136-8-marshal-init-provisions-the-top-level-implementation-artifacts-link`.
- Closes: marshal's `DW-1-5-12`; with the operator's `marshal init` runs, steward's `DW-steward-100-9`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as steward Stories 100.8 to 100.13, label `maintenance`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`. AC3 is shown red: the probe exits 1 and names all eight homes.
- 2026-12-06: implemented; status `in-review`. Changes are uncommitted in the worktree.
  - **What changed.** `cli/init.py`: the `symlink` step now covers both top-level links. A new read-only helper, `_plan_top_level_links` (`cli/init.py:2842`), reads both links through `FsPort` and returns the writes still owed (`planning-artifacts`, then `implementation-artifacts`) or the finding that blocks the step; `run_init` calls it at `:858`, refuses at `:862-864` before either link or the marker is written, and writes at `:868-871`. `_slug_from_symlink_target` takes the link's name. The link is `projects/<slug>/implementation-artifacts`, written with `repoint_symlink_atomic` only when nothing is at the path.
  - **Output shape.** Unchanged: no fifth step, no new key, no new code, so the station contract (`contract.md`) and its meta-tests did not move. `symlink` reads `skipped` when neither link needed a write and `done` when at least one was written. A real directory or file at the path is `MRS-INIT-005` (the nested step's safe refusal, here also for an empty directory and for a file); a link that names another project, or whose target `init` never shaped, is `MRS-INIT-003`; a failed read or write is `MRS-INIT-004`. `init --help`'s description names both links.
  - **Placement.** The helper sits in a closing section of `cli/init.py`, and the edits above it keep their line counts, so no existing `def` moved (checked against `HEAD`). The compiled skill `.claude/skills/pyforge-marshal/0.1.4` cites nine functions of `cli/init.py` by line (`tests/meta/test_skf_domain_skill.py`); a first draft with the helper beside `run_init` moved all nine and failed two of that module's tests.
  - **Left as found, outside this story's surface.** Two docstrings describe the state before this story: `cli/adapters.py:1728-1732` (the smoke scaffold's note that `marshal init` does not create the top-level link) and `core/findings.py:43-50` (`MRS-INIT-005` as the nested path's non-empty directory only). Neither changes behaviour.
  - **Tests.** Sixteen new tests in `tests/unit/test_init.py`, each named `top_level_implementation`: eleven through the fake ports, five through the real `LocalFs` under `tmp_path`. One characterization test, `test_implementation_link_desync_against_a_converged_marker_and_planning_link_blocks_as_before`, sits outside the AC1 selector on purpose: it pins the desync refusal that `verify_scope` already gave, and passes before and after. `tests/meta/test_ad11_write_boundary.py` counts five file-port writes for a fresh `init` (was four) and names the new link. `tests/integration/test_init_worktree.py`: the end-to-end test asserts the link, its target and `verify_scope(home, slug) is None`; the two ignore-file fixtures carry `_bmad-output/implementation-artifacts`, as the repository's `.gitignore:17` and the packaged `model-ignores` template do (without it five teardown and adapters tests read the new link as uncommitted work); one fixture docstring is corrected; and the preflight test reads the harness version from the installed distribution, where it carried the literal `0.11.0` against an installed `0.12.0` (red before this story).
  - **Red before the fix.** AC1's command against the `init.py` of `HEAD` exits 1 with 16 failed: `..._is_created_relative_on_fresh_provision` at `assert target == _top_level_implementation_target("acme")` (`None`); `..._is_written_after_the_nested_backlink_and_before_the_marker` and `..._is_added_to_a_home_converged_without_it_then_a_rerun_writes_nothing` at `assert fs.repoint_calls == [...]` (the link absent from the calls); `..._on_a_real_tree_satisfies_verify_scope_and_a_rerun_changes_nothing` at `assert link.is_symlink()`; and the other twelve at `assert exit_code != EXIT_OK` (`0 != 0`), since `init` ignored the path: `..._naming_another_project_is_refused_and_never_repointed` (two cases), `..._with_an_unrecognized_target_is_refused_and_never_repointed`, `..._real_occupant_is_refused_named_and_never_removed` (three cases), `..._write_failure_reports_mrs_init_004_and_stops_before_the_marker`, `..._read_failure_reports_mrs_init_004_before_any_write`, `..._real_occupant_on_a_real_tree_survives_a_refused_init` (two cases) and `..._dangling_link_on_a_real_tree_is_refused_and_never_repointed` (two cases). The write-boundary meta-test failed at `assert 4 == 5`, and the end-to-end test at the link's `readlink()` (`FileNotFoundError`).
  - **AC1:** exit 0 (16 passed, 185 deselected).
  - **AC2:** unit exit 0 (10225 passed, 17 skipped). Meta exit 1: 4355 passed and one failed, `test_skf_domain_skill.py::test_conda_forge_expert_not_replaced`, which reads the worktree's uncommitted `.claude/skills/conda-forge-expert/` files, another story's work on this branch; with that test deselected the meta suite exits 0 (4354 passed).
  - **Beside the ACs.** `tests/integration/test_init_worktree.py`, slow tests included: exit 0 (15 passed). `ruff check` and `ruff format --check` over the package's `src` and `tests`, and `mypy -p pyforge.marshal`, each run from the package directory in `pyforge-guild` as `scripts/lint_types.py` runs them: exit 0.
  - **AC3 to AC6:** not run in this session. AC3 waits for the operator's `marshal init` runs; in all eight homes the top-level path is absent today, with the marker, the planning link and the nested backlink converged, so each run should write that one link.
- 2026-12-06: after the independent review; status stays `in-review`. The entry above describes the tree before commit `50c846cbac`. At that commit the review recorded AC1 exit 0 (16 passed), the unit suite at 10225 passed and 17 skipped, and the meta suite at 4356 passed. This entry's changes are uncommitted in the worktree.
  - **Every state whose outcome changed from the `init` before this story** (the review's matrix; the entry above named fewer):
    - nothing at the top-level `implementation-artifacts` path: the link is now created. Before, the path was ignored.
    - a real directory or file there: now exit 4 with `MRS-INIT-005`, in every home, a converged one included. Before, it was ignored, and a converged home read every step `skipped` and exited 0.
    - a link there that names another project, in a home the desync guard lets through (the link alone, or beside a marker that agrees with it): now exit 4 with `MRS-INIT-003`. Before, `init` wrote the planning link and the marker for the requested slug beside it and exited 0.
    - a link there with an unrecognized target: now exit 4 with `MRS-INIT-003` in every kind of home, including a converged home that used to read every step `skipped` and exit 0.
    - a `planning-artifacts` link that names another project together with a real directory or file at the `implementation-artifacts` path, in a home with no marker (added after the second review): now exit 4 with `MRS-INIT-003`, because the planning link is judged first and a run reports one finding. At `50c846cbac` this state read `MRS-INIT-005` (exit 4, nothing written either time). Before the story `init` repointed the planning link, ignored the directory, wrote the marker and exited 0.
    - Unchanged: a link that already names the slug is left alone, and a link that names another project against a marker or planning link that contradicts it is the desync guard's `MRS-INIT-003`, as before.
  - **Both top-level links now follow one rule** (operator ruling, 2026-12-06, "Refuse both"). `_plan_top_level_links` (`cli/init.py:2842`) judges both in one loop (`:2889`): nothing there is written, a link that names the slug is left alone, and a link that names another project or whose target `init` did not shape is refused with `MRS-INIT-003` and never repointed, whatever the marker says. The one state this changes for the `planning-artifacts` link: it names another project and the home has no marker, so the desync guard passes. That is now exit 4 with `MRS-INIT-003`; before, `init` repointed the link to the requested slug and exited 0. A planning link with an unrecognized target was already refused by the desync guard, which reads the real tree; the link's own rule now refuses it too.
  - **Not widened: a real directory or file at the `planning-artifacts` path.** It keeps what `init` did before: the write is attempted and the file port refuses to replace real content, so the run exits 4 with `MRS-INIT-004` ("is a real file/directory, not a symlink -- refusing to replace it"), `symlink` and `marker` read `failed`, and nothing is replaced. The `implementation-artifacts` link is not written either, since the planning link is first. The nested backlink step has already run by then, as it always did.
  - **Existing tests.** None pinned the old repointing, and no existing assertion was changed. The three tests that seed a foreign or unshaped planning link (`test_marker_symlink_desync_blocks_before_any_write`, `test_home_agreeing_on_wrong_project_is_refused`, `test_unparseable_symlink_target_blocks_as_desync`) already expected `MRS-INIT-003`. Both suites and `tests/integration/test_init_worktree.py` pass with the test diff holding additions only.
  - **New tests and their red evidence.** Three for the ruling, red against the `init` of `50c846cbac`, each at `assert exit_code != EXIT_OK` (`0 != 0`): `test_top_level_planning_link_naming_another_project_is_refused_with_no_marker`, `test_top_level_planning_link_with_an_unshaped_target_is_refused_by_the_links_own_rule` (seeded in the fake port only, since the desync guard reads the real tree) and `test_top_level_planning_link_naming_another_project_on_a_real_tree_is_never_repointed`. `test_planning_link_real_occupant_keeps_the_file_ports_refusal` (directory, file) is a characterization test, green before and after. `test_top_level_implementation_refusals_hold_on_a_converged_home` (unrecognized link, real directory, real file) pins the matrix's converged-home rows, which had no test: green at `50c846cbac`, and red against the `init` before this story (`50c846cbac^`), each at `assert exit_code != EXIT_OK` (`0 != 0`).
  - **Docstrings corrected**, each keeping its line count: `core/findings.py` (`MRS-INIT-003` and `MRS-INIT-005`), `core/verdict.py:45-48`, `cli/adapters.py:1728-1732`, and the codes paragraph of the module docstring of `cli/init.py` (`:65-70`). No generated doc and no contract table copies those sentences: a search of the tree for each finds these files and Story 1.5's own spec.
  - **This spec.** The Never line on repointing now says what was true before the story and what is true since; the hand-off for the operator's eight runs sits under AC3; the three docstring files joined `surface`.
  - **Results on this tree**, which also holds Story 136.9's change: AC1 exit 0 (19 passed, the sixteen and the three converged-home cases); `-k "top_level_planning_link or planning_link_real_occupant"` on the same file exit 0 (5 passed); unit suite exit 0 (10247 passed, 17 skipped); meta suite exit 1, with 4356 passed and one failed, `test_skf_domain_skill.py::test_conda_forge_expert_not_replaced`, on the worktree's uncommitted `.claude/skills/conda-forge-expert/` files (another story's work on this branch); `tests/integration/test_init_worktree.py`, slow tests included, exit 0 (15 passed); `ruff check`, `ruff format --check` and `mypy -p pyforge.marshal`, run as `scripts/lint_types.py` runs them, exit 0. No function the compiled skill cites moved.
- 2026-12-06: the session's entry on the capability. The citations above said MARSHL-CAP-1 (and, for Story 136.8, MARSHL-CAP-58) are realized with no text change. Scribe's gate read marshal's Spec as behind its memlog, and MARSHL-CAP-1's success line no longer described what `init` provisions or what `preflight` offers. The operator approved the amendment ("Approve amendment", 2026-12-06): MARSHL-CAP-1's success names both top-level links and the two refusals, and says preflight gives its verdict with `--check` and writes nothing. It is recorded on the Spec's memlog and rendered by a script that asserts each anchor once; three lines of `SPEC.md` changed.
- 2026-12-06: the operator ran `marshal init` for each of the eight loop homes from this worktree; each run printed `symlink: done` with `worktree`, `tier3_backlink` and `marker` `skipped`, and each home's `_bmad-output/implementation-artifacts` reads `projects/<slug>/implementation-artifacts`. **AC3 exit 0:** all eight homes resolve their story feed (it exited 1 and named all eight before). The operator's `marshal refresh` then fast-forwarded the homes to `origin/main`, and steward's `prove-landed --no-init` reads 8/8 homes clean.
- 2026-12-06: closing entry, after the second review passed this story. The entry of this date that begins "after the independent review" describes the tree before commit `bcdf088c84`. At that commit the reviewer's runs read 10247 passed and 17 skipped for the unit suite and 4357 passed for the meta suite. One state was missing from that entry's list of changed outcomes and is now in it: a `planning-artifacts` link naming another project beside a real directory or file at the `implementation-artifacts` path, which read `MRS-INIT-005` at `50c846cbac` and reads `MRS-INIT-003` since the planning link is judged first. It was checked on a real temp tree against both versions and against the `init` before the story, which exited 0.
- 2026-12-06: closed. The independent review passed this Story (three passes of the second reviewer); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.
- 2026-12-06: the full local `pr-preflight` at `16c64739b5` passed every lane but `preflight-prove-rows`, which exited 2. The lane proves a `fixed` row at the commit that wrote its `fixed:` line, and this branch wrote the lines in record commits after the commits that fixed the code, so the lane read a record commit as the fix (`ba46c08744`) and could not judge the row. The operator, shown this, ruled "Already fixed (Recommended)": the row reads `already fixed`, naming the Story and its commit, and the by-hand fail-first run the how-to describes (`docs/how-to/run-a-deferral-burn-down.md`, step 2) is recorded here.
  - **`DW-1-5-12`, by hand.** A scratch copy of marshal's package at commit `50c846cbac` (`git archive`, outside the checkout), run in `pyforge-marshal` with the copy's sources first on `PYTHONPATH`. With `src/pyforge/marshal/cli/init.py` as the commit's parent held it, `tests/unit/test_init.py::test_top_level_implementation_link_is_created_relative_on_fresh_provision` exits 1 on `assert None == PosixPath('projects/acme/implementation-artifacts')`. With the file as the commit holds it: exit 0, 1 passed.

## Criteria from v6 epics.md (Story 136.8)

As an operator who runs the bmad-loop orchestrator in a loop home that `marshal init` provisioned,
I want the home to carry the top-level `_bmad-output/implementation-artifacts` link the installed BMAD configuration points at,
So that bmad-loop and every consumer that resolves that configuration finds the home's story feed, and none writes a second Tier-3 store one level up.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-58 (concurrent loop homes with single-sourced Tier-3 state), realized with no text change, and MARSHL-CAP-1 (loop homes and isolation), amended in its success line by the memlog decision of 2026-12-06; AD-11 and AD-21 (every write through marshal's own ports; reconcile, then act) hold; no AD moves • Dream 2026-12-06 (a home `marshal init` provisions resolves its story feed) • closes `DW-1-5-12`
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1: it restores the single path the capability promises; a flag would keep a home without a story feed reachable)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py`, the unit tests of `marshal init` under `src/shared/packages/pyforge-marshal/tests/unit/`, the station contract and its meta-tests only where `init`'s output gains a step, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md`, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-136-8-marshal-init-provisions-the-top-level-implementation-artifacts-link.md`
**Given** `marshal init` writes a home's nested Tier-3 backlink, its `planning-artifacts` link and its marker, and never the top-level `_bmad-output/implementation-artifacts` link (`DW-1-5-12`); the installed `_bmad/bmm/config.yaml` resolves `implementation_artifacts` to that top-level path; so on 2026-12-06 `bmad_loop.bmadconfig.load_paths` names a sprint status that does not exist in each of the eight loop homes, `bmad-loop validate` reports it as a problem, and steward's `prove-landed` reads red; and the operator ruled the fix on 2026-12-06
**When** `marshal init <slug>` also makes `_bmad-output/implementation-artifacts` a relative link to `projects/<slug>/implementation-artifacts`, through marshal's own file port, after the nested backlink exists
**Then** a home `marshal init` provisions resolves its story feed, and `verify_scope` reads the marker and both links as agreeing; a re-run on a converged home writes nothing and exits 0; a link that names another project is reported as scope drift and not repointed, as today; and a real directory at that path is never deleted or replaced: `init` refuses, names it and exits non-zero
**And** no other step of `init` changes; every write goes through marshal's ports; the station contract and its meta-tests move with any change to `init`'s output; `DW-1-5-12` is closed with file:line evidence; both marshal suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass; and after the operator runs `marshal init` for each of the eight homes, each home's story feed resolves
**Status:** done
